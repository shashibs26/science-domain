from dotenv import load_dotenv
from pathlib import Path
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

import os
import uuid
import logging
from datetime import datetime, timezone, timedelta
from typing import List, Optional

import bcrypt
import jwt
from fastapi import FastAPI, APIRouter, HTTPException, Depends, Request, Response, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
from pydantic import BaseModel, Field, EmailStr, ConfigDict

# ---------- DB ----------
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# ---------- App ----------
app = FastAPI(title="Scientist Portfolio API")
api = APIRouter(prefix="/api")
bearer_scheme = HTTPBearer(auto_error=False)

JWT_ALGORITHM = "HS256"


def get_jwt_secret() -> str:
    return os.environ["JWT_SECRET"]


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))


def create_access_token(user_id: str, email: str) -> str:
    payload = {
        "sub": user_id,
        "email": email,
        "exp": datetime.now(timezone.utc) + timedelta(hours=8),
        "type": "access",
    }
    return jwt.encode(payload, get_jwt_secret(), algorithm=JWT_ALGORITHM)


def create_refresh_token(user_id: str) -> str:
    payload = {
        "sub": user_id,
        "exp": datetime.now(timezone.utc) + timedelta(days=7),
        "type": "refresh",
    }
    return jwt.encode(payload, get_jwt_secret(), algorithm=JWT_ALGORITHM)


async def get_current_user(
    request: Request,
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(bearer_scheme),
) -> dict:
    token = request.cookies.get("access_token")
    if not token and credentials:
        token = credentials.credentials
    if not token:
        raise HTTPException(status_code=401, detail="Not authenticated")
    try:
        payload = jwt.decode(token, get_jwt_secret(), algorithms=[JWT_ALGORITHM])
        if payload.get("type") != "access":
            raise HTTPException(status_code=401, detail="Invalid token type")
        user = await db.users.find_one({"id": payload["sub"]})
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        user.pop("_id", None)
        user.pop("password_hash", None)
        return user
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")


# ---------- Models ----------
def new_id() -> str:
    return str(uuid.uuid4())


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class User(BaseModel):
    id: str
    email: str
    name: str
    role: str


class Profile(BaseModel):
    model_config = ConfigDict(extra="ignore")
    name: str = "Dr. Your Name"
    title: str = "Assistant Scientist"
    tagline: str = "Bridging bioelectronics, neuroengineering, and computational biology."
    affiliation: str = "Your Institution"
    location: str = "City, Country"
    email: str = "you@institution.edu"
    bio: str = (
        "I am an interdisciplinary scientist working at the intersection of biomedical engineering, "
        "bioelectronics, neuroengineering, materials science, computational biology, systems biology, "
        "and device physics."
    )
    interests: List[str] = Field(default_factory=lambda: [
        "Bioelectronics", "Neuroengineering", "Materials Science",
        "Computational Biology", "Systems Biology", "Device Physics"
    ])
    portrait_url: str = ""
    hero_image_url: str = ""
    socials: dict = Field(default_factory=lambda: {
        "google_scholar": "", "orcid": "", "github": "",
        "linkedin": "", "twitter": ""
    })


class ResearchProject(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=new_id)
    title: str
    summary: str
    description: str = ""
    tags: List[str] = Field(default_factory=list)
    image_url: str = ""
    year: Optional[int] = None
    link: str = ""
    span: str = "default"  # default | tall | wide


class Publication(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=new_id)
    title: str
    authors: str
    venue: str
    year: int
    topic: str = ""
    doi: str = ""
    pdf_url: str = ""
    link: str = ""


class CVEntry(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=new_id)
    category: str  # education | experience | award | skill
    title: str
    organization: str = ""
    location: str = ""
    start_year: Optional[int] = None
    end_year: Optional[int] = None
    description: str = ""


class LabMember(BaseModel):
    name: str
    role: str
    bio: str = ""
    image_url: str = ""


class LabInfo(BaseModel):
    model_config = ConfigDict(extra="ignore")
    name: str = "Interdisciplinary Bioelectronics Lab"
    description: str = "We engineer the interface between living systems and electronics."
    location: str = ""
    equipment: List[str] = Field(default_factory=list)
    members: List[LabMember] = Field(default_factory=list)
    collaborators: List[str] = Field(default_factory=list)
    image_url: str = ""


class Post(BaseModel):
    model_config = ConfigDict(extra="ignore")
    id: str = Field(default_factory=new_id)
    title: str
    slug: str
    excerpt: str = ""
    body: str
    cover_url: str = ""
    published_at: str = Field(default_factory=now_iso)
    tags: List[str] = Field(default_factory=list)


# ---------- Auth Endpoints ----------
@api.post("/auth/login")
async def login(payload: LoginRequest, response: Response):
    user = await db.users.find_one({"email": payload.email.lower()})
    if not user or not verify_password(payload.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    access = create_access_token(user["id"], user["email"])
    refresh = create_refresh_token(user["id"])
    response.set_cookie("access_token", access, httponly=True, secure=True,
                        samesite="none", max_age=8 * 3600, path="/")
    response.set_cookie("refresh_token", refresh, httponly=True, secure=True,
                        samesite="none", max_age=7 * 86400, path="/")
    return {
        "user": {"id": user["id"], "email": user["email"], "name": user["name"], "role": user["role"]},
        "access_token": access,
    }


@api.post("/auth/logout")
async def logout(response: Response):
    response.delete_cookie("access_token", path="/")
    response.delete_cookie("refresh_token", path="/")
    return {"ok": True}


@api.get("/auth/me")
async def me(user: dict = Depends(get_current_user)):
    return {"id": user["id"], "email": user["email"], "name": user["name"], "role": user["role"]}


# ---------- Profile ----------
@api.get("/profile")
async def get_profile():
    doc = await db.profile.find_one({"_singleton": True}, {"_id": 0, "_singleton": 0})
    if not doc:
        doc = Profile().model_dump()
        await db.profile.insert_one({**doc, "_singleton": True})
    return doc


@api.put("/profile")
async def update_profile(profile: Profile, user: dict = Depends(get_current_user)):
    data = profile.model_dump()
    await db.profile.update_one({"_singleton": True}, {"$set": data}, upsert=True)
    return data


# ---------- Research ----------
@api.get("/research")
async def list_research():
    items = await db.research.find({}, {"_id": 0}).to_list(500)
    items.sort(key=lambda x: (x.get("year") or 0), reverse=True)
    return items


@api.post("/research")
async def create_research(item: ResearchProject, user: dict = Depends(get_current_user)):
    data = item.model_dump()
    await db.research.insert_one({**data})
    return data


@api.put("/research/{item_id}")
async def update_research(item_id: str, item: ResearchProject, user: dict = Depends(get_current_user)):
    data = item.model_dump()
    data["id"] = item_id
    await db.research.update_one({"id": item_id}, {"$set": data}, upsert=True)
    return data


@api.delete("/research/{item_id}")
async def delete_research(item_id: str, user: dict = Depends(get_current_user)):
    await db.research.delete_one({"id": item_id})
    return {"ok": True}


# ---------- Publications ----------
@api.get("/publications")
async def list_publications():
    items = await db.publications.find({}, {"_id": 0}).to_list(1000)
    items.sort(key=lambda x: (x.get("year") or 0), reverse=True)
    return items


@api.post("/publications")
async def create_publication(item: Publication, user: dict = Depends(get_current_user)):
    data = item.model_dump()
    await db.publications.insert_one({**data})
    return data


@api.put("/publications/{item_id}")
async def update_publication(item_id: str, item: Publication, user: dict = Depends(get_current_user)):
    data = item.model_dump()
    data["id"] = item_id
    await db.publications.update_one({"id": item_id}, {"$set": data}, upsert=True)
    return data


@api.delete("/publications/{item_id}")
async def delete_publication(item_id: str, user: dict = Depends(get_current_user)):
    await db.publications.delete_one({"id": item_id})
    return {"ok": True}


# ---------- CV ----------
@api.get("/cv")
async def list_cv():
    items = await db.cv.find({}, {"_id": 0}).to_list(500)
    cat_order = {"education": 0, "experience": 1, "award": 2, "skill": 3}
    items.sort(key=lambda x: (cat_order.get(x.get("category", ""), 9), -(x.get("start_year") or 0)))
    return items


@api.post("/cv")
async def create_cv(item: CVEntry, user: dict = Depends(get_current_user)):
    data = item.model_dump()
    await db.cv.insert_one({**data})
    return data


@api.put("/cv/{item_id}")
async def update_cv(item_id: str, item: CVEntry, user: dict = Depends(get_current_user)):
    data = item.model_dump()
    data["id"] = item_id
    await db.cv.update_one({"id": item_id}, {"$set": data}, upsert=True)
    return data


@api.delete("/cv/{item_id}")
async def delete_cv(item_id: str, user: dict = Depends(get_current_user)):
    await db.cv.delete_one({"id": item_id})
    return {"ok": True}


# ---------- Lab ----------
@api.get("/lab")
async def get_lab():
    doc = await db.lab.find_one({"_singleton": True}, {"_id": 0, "_singleton": 0})
    if not doc:
        doc = LabInfo().model_dump()
        await db.lab.insert_one({**doc, "_singleton": True})
    return doc


@api.put("/lab")
async def update_lab(lab: LabInfo, user: dict = Depends(get_current_user)):
    data = lab.model_dump()
    await db.lab.update_one({"_singleton": True}, {"$set": data}, upsert=True)
    return data


# ---------- Posts ----------
@api.get("/posts")
async def list_posts():
    items = await db.posts.find({}, {"_id": 0}).to_list(500)
    items.sort(key=lambda x: x.get("published_at", ""), reverse=True)
    return items


@api.get("/posts/{slug}")
async def get_post(slug: str):
    item = await db.posts.find_one({"slug": slug}, {"_id": 0})
    if not item:
        raise HTTPException(status_code=404, detail="Post not found")
    return item


@api.post("/posts")
async def create_post(item: Post, user: dict = Depends(get_current_user)):
    data = item.model_dump()
    await db.posts.insert_one({**data})
    return data


@api.put("/posts/{item_id}")
async def update_post(item_id: str, item: Post, user: dict = Depends(get_current_user)):
    data = item.model_dump()
    data["id"] = item_id
    await db.posts.update_one({"id": item_id}, {"$set": data}, upsert=True)
    return data


@api.delete("/posts/{item_id}")
async def delete_post(item_id: str, user: dict = Depends(get_current_user)):
    await db.posts.delete_one({"id": item_id})
    return {"ok": True}


@api.get("/health")
async def health():
    return {"status": "ok"}


# ---------- Seeding ----------
async def seed_admin():
    email = os.environ.get("ADMIN_EMAIL", "admin@portfolio.com").lower()
    password = os.environ.get("ADMIN_PASSWORD", "admin123")
    existing = await db.users.find_one({"email": email})
    if not existing:
        await db.users.insert_one({
            "id": new_id(),
            "email": email,
            "password_hash": hash_password(password),
            "name": "Admin",
            "role": "admin",
            "created_at": now_iso(),
        })
    elif not verify_password(password, existing["password_hash"]):
        await db.users.update_one({"email": email},
                                  {"$set": {"password_hash": hash_password(password)}})


async def seed_demo_content():
    # Profile
    if not await db.profile.find_one({"_singleton": True}):
        p = Profile(
            name="Dr. Aria Chen",
            title="Assistant Scientist",
            tagline="Engineering the interface between living systems and electronics.",
            affiliation="Institute for Bioelectronic Medicine",
            location="Cambridge, MA",
            email="aria.chen@institute.edu",
            bio=(
                "I am an interdisciplinary scientist with research spanning biomedical engineering, "
                "bioelectronics, neuroengineering, materials science, computational biology, "
                "systems biology, and device physics. My work centers on designing soft, "
                "biocompatible devices that read from and write to biological systems, and on "
                "the computational models that make that conversation meaningful."
            ),
            interests=["Bioelectronics", "Neuroengineering", "Soft Materials",
                       "Computational Biology", "Systems Biology", "Device Physics"],
            portrait_url="https://images.unsplash.com/photo-1618053448492-2b629c2c912c?crop=entropy&cs=srgb&fm=jpg&q=85&w=940",
            hero_image_url="https://images.pexels.com/photos/8442030/pexels-photo-8442030.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
            socials={
                "google_scholar": "https://scholar.google.com",
                "orcid": "https://orcid.org",
                "github": "https://github.com",
                "linkedin": "https://linkedin.com",
                "twitter": "",
            },
        ).model_dump()
        await db.profile.insert_one({**p, "_singleton": True})

    if await db.research.count_documents({}) == 0:
        items = [
            ResearchProject(title="Soft Neural Probes", summary="Conformal arrays for chronic neural recording.",
                            description="Designing PEDOT:PSS-coated flexible electrode arrays that conform to cortical tissue, enabling stable single-unit recordings for over six months.",
                            tags=["Bioelectronics", "Neuroengineering", "Materials"], year=2025,
                            image_url="https://images.pexels.com/photos/9574397/pexels-photo-9574397.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
                            span="tall"),
            ResearchProject(title="Computational Models of Cortical Dynamics", summary="Spiking network models calibrated to in-vivo recordings.",
                            description="A spike-based encoder/decoder framework that bridges device-level signals with population dynamics.",
                            tags=["Computational Biology", "Systems Biology"], year=2024,
                            image_url="https://images.unsplash.com/photo-1511174511562-5f7f18b874f8?crop=entropy&cs=srgb&fm=jpg&q=85&w=940",
                            span="wide"),
            ResearchProject(title="Mixed Ionic-Electronic Conductors", summary="Designing transistors that speak the language of ions.",
                            description="Organic electrochemical transistors (OECTs) tuned for sub-millivolt biological signals.",
                            tags=["Device Physics", "Materials"], year=2024,
                            image_url="https://images.unsplash.com/photo-1579154204601-01588f351e67?crop=entropy&cs=srgb&fm=jpg&q=85&w=940",
                            span="default"),
            ResearchProject(title="Closed-loop Neuromodulation", summary="Adaptive stimulation guided by on-device inference.",
                            description="Edge-AI closed-loop control of deep brain stimulation parameters.",
                            tags=["Neuroengineering", "Bioelectronics"], year=2023,
                            image_url="https://images.pexels.com/photos/8442030/pexels-photo-8442030.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
                            span="default"),
        ]
        for it in items:
            await db.research.insert_one(it.model_dump())

    if await db.publications.count_documents({}) == 0:
        pubs = [
            Publication(title="Conformal PEDOT:PSS arrays for chronic cortical recording",
                        authors="A. Chen, R. Patel, S. Liu, M. Okafor",
                        venue="Nature Biomedical Engineering", year=2025,
                        topic="Bioelectronics", doi="10.1038/example.2025", link="#"),
            Publication(title="Decoding cortical dynamics with spike-based generative models",
                        authors="A. Chen, J. Martinez, K. Nair",
                        venue="Neuron", year=2024, topic="Computational Biology", doi="10.1016/example.2024", link="#"),
            Publication(title="OECTs for subthreshold biosignal amplification",
                        authors="A. Chen, T. Yamada", venue="Advanced Materials",
                        year=2024, topic="Device Physics", doi="10.1002/example.2024", link="#"),
            Publication(title="Adaptive deep brain stimulation via edge inference",
                        authors="A. Chen, P. Ngugi, L. Romano", venue="Science Translational Medicine",
                        year=2023, topic="Neuroengineering", doi="10.1126/example.2023", link="#"),
            Publication(title="Systems-level analysis of inflammation post-implant",
                        authors="A. Chen, D. Park", venue="Cell Systems",
                        year=2022, topic="Systems Biology", doi="10.1016/example.2022", link="#"),
        ]
        for p in pubs:
            await db.publications.insert_one(p.model_dump())

    if await db.cv.count_documents({}) == 0:
        cv = [
            CVEntry(category="education", title="Ph.D. Biomedical Engineering",
                    organization="Stanford University", location="Stanford, CA",
                    start_year=2017, end_year=2022,
                    description="Dissertation on soft bioelectronic interfaces."),
            CVEntry(category="education", title="B.S. Materials Science & Engineering",
                    organization="MIT", location="Cambridge, MA",
                    start_year=2013, end_year=2017),
            CVEntry(category="experience", title="Assistant Scientist",
                    organization="Institute for Bioelectronic Medicine",
                    location="Cambridge, MA", start_year=2023,
                    description="Leading the Soft Interfaces group."),
            CVEntry(category="experience", title="Postdoctoral Fellow",
                    organization="Harvard SEAS", location="Cambridge, MA",
                    start_year=2022, end_year=2023),
            CVEntry(category="award", title="NIH Pathway to Independence Award",
                    organization="NIH", start_year=2024),
            CVEntry(category="award", title="MIT Technology Review Innovators Under 35",
                    organization="MIT Technology Review", start_year=2023),
            CVEntry(category="skill", title="Microfabrication & Cleanroom processes"),
            CVEntry(category="skill", title="Python · PyTorch · JAX"),
            CVEntry(category="skill", title="In-vivo electrophysiology"),
        ]
        for e in cv:
            await db.cv.insert_one(e.model_dump())

    if not await db.lab.find_one({"_singleton": True}):
        lab = LabInfo(
            name="Soft Interfaces Lab",
            description="An interdisciplinary group designing the next generation of bioelectronic devices, and the computational tools to understand the signals they record.",
            location="Building 9, Institute for Bioelectronic Medicine",
            equipment=[
                "Class 100 cleanroom access (lithography, e-beam)",
                "Multichannel in-vivo electrophysiology rig",
                "Two-photon microscope (custom)",
                "GPU compute cluster (8x A100)",
                "Materials characterization: SEM, XRD, AFM",
            ],
            members=[
                LabMember(name="Aria Chen, Ph.D.", role="Principal Investigator",
                          bio="Assistant Scientist. PI of the Soft Interfaces Lab."),
                LabMember(name="Rohan Patel", role="Postdoctoral Fellow",
                          bio="Soft electronics & microfabrication."),
                LabMember(name="Sara Liu", role="Graduate Student",
                          bio="Closed-loop neuromodulation."),
                LabMember(name="Marcus Okafor", role="Graduate Student",
                          bio="Computational models of cortical dynamics."),
            ],
            collaborators=["Stanford Neurosciences", "EPFL Neuro-X", "Riken CBS"],
            image_url="https://images.unsplash.com/photo-1579154204601-01588f351e67?crop=entropy&cs=srgb&fm=jpg&q=85&w=940",
        ).model_dump()
        await db.lab.insert_one({**lab, "_singleton": True})

    if await db.posts.count_documents({}) == 0:
        posts = [
            Post(title="Welcome to the Lab", slug="welcome-to-the-lab",
                 excerpt="A short note on what we work on and where this site is going.",
                 body="This is the lab's news feed. Expect posts on new papers, lab milestones, and ideas in progress.",
                 tags=["News"],
                 cover_url="https://images.pexels.com/photos/8442030/pexels-photo-8442030.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940"),
            Post(title="New paper in Nature BME", slug="new-paper-nbme-2025",
                 excerpt="Our work on conformal PEDOT:PSS arrays is out.",
                 body="We are excited to share our latest paper on chronic cortical recordings using conformal PEDOT:PSS arrays.",
                 tags=["Publication", "Bioelectronics"],
                 cover_url="https://images.unsplash.com/photo-1511174511562-5f7f18b874f8?crop=entropy&cs=srgb&fm=jpg&q=85&w=940"),
        ]
        for p in posts:
            await db.posts.insert_one(p.model_dump())


@app.on_event("startup")
async def on_startup():
    await db.users.create_index("email", unique=True)
    await db.research.create_index("id", unique=True)
    await db.publications.create_index("id", unique=True)
    await db.cv.create_index("id", unique=True)
    await db.posts.create_index("slug", unique=True)
    await seed_admin()
    await seed_demo_content()


@app.on_event("shutdown")
async def on_shutdown():
    client.close()


app.include_router(api)

# CORS — must allow credentials with explicit origin
frontend_url = os.environ.get("FRONTEND_URL", "*")
cors_origins = os.environ.get("CORS_ORIGINS", "*").split(",")
allow_origins = [frontend_url] if frontend_url != "*" else cors_origins

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins + ["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
