"""One-shot script to populate the portfolio DB with Shashi Bhushan Srivastava's CV data."""
import asyncio
import os
import uuid
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv(Path(__file__).parent / ".env")

client = AsyncIOMotorClient(os.environ["MONGO_URL"])
db = client[os.environ["DB_NAME"]]


def nid():
    return str(uuid.uuid4())


def now_iso():
    return datetime.now(timezone.utc).isoformat()


PROFILE = {
    "name": "Shashi Bhushan Srivastava",
    "title": "Research Scientist / Instructor II",
    "tagline": "Bridging device engineering, bioelectronics, biophotonics, and AI to restore vision.",
    "affiliation": "Henry Ford Health",
    "location": "Detroit, Michigan, USA",
    "email": "ssrivas4@hfhs.org",
    "bio": (
        "I am a researcher with more than 8 years of academic experience bridging device "
        "engineering, bioelectronics, biophotonics, and AI. I bring a rare combination of "
        "device physics & engineering and biophysics expertise. My toolkit spans patch-clamp "
        "electrophysiology, microfabrication (photomask/CAD, lift-off), two-photon and "
        "confocal/time-resolved fluorescence microscopy, photo-electrical stimulation, and "
        "electrochemical impedance spectroscopy.\n\n"
        "On the computational side, I am developing a metasurface-assisted biointerface "
        "(retina implant) by solving multiphysics problems using AI-enabled COMSOL Multiphysics, "
        "and a Python framework that integrates mechanistic ODE / Hodgkin–Huxley models with "
        "deep learning for prediction and control.\n\n"
        "My current work at Henry Ford Health focuses on retinal implants and the classification "
        "of retinal ganglion cells for bionic vision. My long-term goal is to develop a "
        "comprehensive understanding of vision pathways — and a real solution for color vision."
    ),
    "interests": [
        "Bioelectronics", "Biophotonics", "Retinal Prostheses",
        "Device Physics", "Microfabrication",
        "Patch-clamp Electrophysiology", "Metasurfaces",
        "COMSOL Multiphysics", "Deep Learning & ODE Modeling",
    ],
    "portrait_url": "https://images.unsplash.com/photo-1618053448492-2b629c2c912c?crop=entropy&cs=srgb&fm=jpg&q=85&w=940",
    "hero_image_url": "https://images.pexels.com/photos/8442030/pexels-photo-8442030.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
    "socials": {
        "google_scholar": "https://scholar.google.com/citations?user=8Jd7J0UAAAAJ",
        "orcid": "https://orcid.org/0000-0002-7077-9932",
        "github": "",
        "linkedin": "",
        "twitter": "",
    },
}


RESEARCH = [
    {
        "id": nid(),
        "title": "Photovoltaic Biointerfaces for Retinal Prostheses",
        "summary": "Quantum-dot and organic photocapacitors that translate light into the electrical language of neurons — toward implants that restore vision without external power.",
        "description": "Developing flexible Cu2SnS3 and perovskite quantum-dot biointerfaces, plasmon-coupled photocapacitors, and bulk-heterojunction devices that stimulate retinal neurons under low light intensity. Work spans device design, microfabrication, patch-clamp validation, and characterization.",
        "tags": ["Bioelectronics", "Biophotonics", "Retinal Prostheses"],
        "image_url": "https://images.pexels.com/photos/9574397/pexels-photo-9574397.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
        "year": 2026,
        "link": "",
        "span": "tall",
    },
    {
        "id": nid(),
        "title": "Metasurface-Assisted Bioelectronics",
        "summary": "Photonic metasurfaces that sharpen the spatial resolution of retinal implants — engineered with AI-enabled COMSOL multiphysics.",
        "description": "Zinc-oxide metasurface designs that bridge photonic innovation with biomedical implants, validated by multiphysics simulation and polarization-modulated photostimulation experiments.",
        "tags": ["Metasurfaces", "Biophotonics", "Multiphysics"],
        "image_url": "https://images.unsplash.com/photo-1511174511562-5f7f18b874f8?crop=entropy&cs=srgb&fm=jpg&q=85&w=940",
        "year": 2025,
        "link": "",
        "span": "wide",
    },
    {
        "id": nid(),
        "title": "AI + Hodgkin–Huxley: A Python Framework",
        "summary": "Mechanistic ODE neuron models fused with deep learning for prediction and control of stimulated cells.",
        "description": "Building a Python framework that integrates Hodgkin–Huxley dynamics with neural networks — a hybrid mechanistic-ML approach to model and control device–neuron interactions.",
        "tags": ["AI", "Computational Modeling", "Neuroengineering"],
        "image_url": "https://images.unsplash.com/photo-1579154204601-01588f351e67?crop=entropy&cs=srgb&fm=jpg&q=85&w=940",
        "year": 2025,
        "link": "",
        "span": "default",
    },
    {
        "id": nid(),
        "title": "Patch-Clamp Characterization of Photovoltaic Implants",
        "summary": "Electrochemical impedance spectroscopy and whole-cell patch-clamp at the device–neuron interface.",
        "description": "Designed and executed patch-clamp studies, built photo-stimulation rigs from first principles, and characterized capacitive vs. Faradaic charge transfer in candidate implant materials.",
        "tags": ["Electrophysiology", "Device Physics"],
        "image_url": "https://images.pexels.com/photos/8442030/pexels-photo-8442030.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
        "year": 2024,
        "link": "",
        "span": "default",
    },
    {
        "id": nid(),
        "title": "Organic Solar Cells & Interface Engineering",
        "summary": "Buffer-layer engineering and ternary blends for efficient, stable organic photovoltaics.",
        "description": "Investigations into ZnO / fullerene cathode buffer layers, non-fullerene acceptors, and buried planar interfaces — published in Solar RRL, Physica Status Solidi, JPCM, and JPC C.",
        "tags": ["Organic Photovoltaics", "Materials"],
        "image_url": "https://images.unsplash.com/photo-1511174511562-5f7f18b874f8?crop=entropy&cs=srgb&fm=jpg&q=85&w=940",
        "year": 2022,
        "link": "",
        "span": "default",
    },
    {
        "id": nid(),
        "title": "Luminescent Solar Concentrators",
        "summary": "Large-area, ecofriendly LSCs using Cu-doped InP quantum dots and fluorescent proteins.",
        "description": "High-performance luminescent waveguides integrated in-situ with organic solar cells — toward indoor IoT power harvesting.",
        "tags": ["Quantum Dots", "Energy Harvesting"],
        "image_url": "https://images.pexels.com/photos/9574397/pexels-photo-9574397.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
        "year": 2020,
        "link": "",
        "span": "default",
    },
]


def pub(title, authors, venue, year, topic="", doi="", link=""):
    return {"id": nid(), "title": title, "authors": authors, "venue": venue,
            "year": year, "topic": topic, "doi": doi, "pdf_url": "", "link": link or (f"https://doi.org/{doi}" if doi else "")}


PUBLICATIONS = [
    pub("Smart photocapacitive Cu2SnS3 quantum dots-based flexible biointerface for retinal-inspired photoelectrical stimulation",
        "Srivastava, S. B. et al.", "npj Flexible Electronics", 2026, "Bioelectronics"),
    pub("Metasurface-assisted bioelectronics: Bridging photonic innovation with biomedical implants",
        "Mohammadiaria, M. S., Srivastava, S. B.", "Nature Light: Science & Applications", 2025, "Bioelectronics"),
    pub("Mechanistic insights into excitonic and electrostatic stimulation of cells by photovoltaic substrates / nanocrystals and through light polarization modulation",
        "Mohammadiaria, M., Rathbun, D. L., Kamita, M., Srivastava, S. B.", "PLoS One", 2025, "Bioelectronics"),
    pub("Zinc oxide and PEIE as electron transport layers: an in-depth investigation of optoelectronic behaviour in inverted organic solar cells",
        "Khanam, L., Mukherjee, U., Srivastava, S. B., Singh, S. P.", "Physica Scripta", 2025, "Organic Photovoltaics"),
    pub("Perovskite Quantum Dot-Based Photovoltaic Biointerface for Photostimulation of Neurons",
        "Vanalakar, S. A., Srivastava, S. B., Nizamoglu, S. et al.", "IEEE Transactions on Biomedical Engineering", 2024, "Bioelectronics"),
    pub("Investigating the Role of Cathode Buffer Layers based on Zinc Oxide with Surface-rich Graded Fullerene Isomers in Tuning the Interfacial Properties of Organic Solar Cells",
        "Srivastava, S. B., Singh, S. P. et al.", "Solar RRL", 2022, "Organic Photovoltaics"),
    pub("Non-fullerene acceptor-based nanomorphology enhancement for efficient ternary organic solar cells",
        "Khanam, L., Srivastava, S. B., Singh, S. P. et al.", "Physica Status Solidi A", 2022, "Organic Photovoltaics"),
    pub("Luminescent waveguides in-situ integrated with organic solar cells for internet of things",
        "Sadeghi, S., Srivastava, S. B., Nizamoglu, S. et al.", "arXiv:2103.11677", 2021, "Energy Harvesting"),
    pub("Nanoengineering InP Quantum Dot-based Photoactive Biointerfaces for Optical Control of Neurons",
        "Karatum, O., Srivastava, S. B., Nizamoglu, S. et al.", "Frontiers in Neuroscience", 2021, "Bioelectronics"),
    pub("Bulk-heterojunction photocapacitors with high open-circuit voltage for low light intensity photostimulation of neurons",
        "Srivastava, S. B., Nizamoglu, S. et al.", "Journal of Materials Chemistry C", 2021, "Bioelectronics"),
    pub("Organic photovoltaic pseudocapacitors for neurostimulation",
        "Han, M., Srivastava, S. B., Nizamoglu, S. et al.", "ACS Applied Materials & Interfaces", 2020, "Bioelectronics"),
    pub("Efficient photocapacitors via ternary hybrid photovoltaic optimization for photostimulation of neurons",
        "Srivastava, S. B., Nizamoglu, S. et al.", "Biomedical Optics Express", 2020, "Bioelectronics"),
    pub("Bidirectional Optical Neuromodulation Using Capacitive Charge-Transfer",
        "Melikov, R., Srivastava, S. B., Nizamoglu, S. et al.", "Biomedical Optics Express", 2020, "Bioelectronics"),
    pub("Plasmon-Coupled Photocapacitor Neuromodulators",
        "Srivastava, S. B., Melikov, R., Nizamoglu, S. et al.", "ACS Applied Materials & Interfaces", 2020, "Bioelectronics"),
    pub("High-performance, large-area and ecofriendly luminescent solar concentrators using copper-doped InP quantum dots",
        "Sadeghi, S., Srivastava, S. B., Nizamoglu, S. et al.", "iScience", 2020, "Energy Harvesting"),
    pub("Perovskite-based optoelectronic biointerfaces for non-bias-assisted photostimulation of cells",
        "Srivastava, S. B., Aria, M. M., Nizamoglu, S. et al.", "Advanced Materials Interfaces", 2019, "Bioelectronics"),
    pub("Band alignment engineers Faradaic and capacitive photostimulation of neurons without surface modification",
        "Srivastava, S. B., Nizamoglu, S. et al.", "Physical Review Applied", 2019, "Bioelectronics"),
    pub("Light-emitting devices based on type-II InP/ZnO quantum dots",
        "Karatum, O., Srivastava, S. B. et al.", "ACS Photonics", 2019, "Optoelectronics"),
    pub("Structure-property relationship in an organic semiconductor: Insights from energy frameworks, charge density analysis, and diode devices",
        "Jha, K. K., Srivastava, S. B. et al.", "Crystal Growth & Design", 2019, "Materials"),
    pub("Ecofriendly and efficient luminescent solar concentrators based on fluorescent proteins",
        "Sadeghi, S., Srivastava, S. B. et al.", "ACS Applied Materials & Interfaces", 2019, "Energy Harvesting"),
    pub("Investigation of the buried planar interfaces in multi-layered inverted organic solar cells using X-ray reflectivity and impedance spectroscopy",
        "Srivastava, S. B., Singh, S. P. et al.", "Journal of Physics: Condensed Matter", 2019, "Organic Photovoltaics"),
    pub("High quality quantum dots polymeric films as color converters for smart phone display technology",
        "Sadeghi, S., Srivastava, S. B. et al.", "Materials Research Express", 2018, "Quantum Dots"),
    pub("Resistive switching behavior in oxygen ion irradiated TiO2-x films",
        "Barman, A., Srivastava, S. B. et al.", "Journal of Physics D: Applied Physics", 2018, "Materials"),
    pub("Sustainable one-step strategy towards low-temperature curable superparamagnetic composite based on iron nanoparticles and cardanol benzoxazine",
        "Monisha, M., Srivastava, S. B. et al.", "Journal of Materials Chemistry A", 2018, "Materials"),
    pub("Probing the flat-band potential and effective electronic carrier density in vertically aligned nitrogen-doped diamond nanorods via electrochemical methods",
        "Bhattacharya, G., Srivastava, S. B. et al.", "Electrochimica Acta", 2017, "Materials"),
    pub("Molecular-shape-induced efficiency enhancement in PC61BM and PC71BM based ternary blend organic solar cells",
        "Srivastava, S. B., Singh, S. P. et al.", "The Journal of Physical Chemistry C", 2017, "Organic Photovoltaics"),
    pub("Analysis of degradation mechanisms in donor-acceptor copolymer based organic photovoltaic devices using impedance spectroscopy",
        "Srivastava, S. B., Singh, S. P. et al.", "Materials Research Express", 2016, "Organic Photovoltaics"),
    pub("Charge transport studies in donor-acceptor block copolymer PDPP-TNT and PC71BM based bulk-heterojunction organic photovoltaic devices",
        "Srivastava, S. B., Singh, S. P. et al.", "AIP Advances", 2015, "Organic Photovoltaics"),
]


CV = [
    # Education
    {"id": nid(), "category": "education", "title": "Ph.D. in Physics", "organization": "Shiv Nadar University", "location": "India",
     "start_year": 2013, "end_year": 2018, "description": "Doctoral research on organic photovoltaic devices and charge transport."},
    {"id": nid(), "category": "education", "title": "M.Tech.", "organization": "Indian Institute of Technology Delhi (IIT Delhi)", "location": "New Delhi, India",
     "start_year": 2005, "end_year": 2007, "description": ""},
    {"id": nid(), "category": "education", "title": "M.S. in Physics", "organization": "Banaras Hindu University (BHU)", "location": "India",
     "start_year": 2001, "end_year": 2003, "description": ""},
    {"id": nid(), "category": "education", "title": "B.S. in Science", "organization": "Ewing Christian College", "location": "India",
     "start_year": 1998, "end_year": 2001, "description": ""},
    {"id": nid(), "category": "education", "title": "Certificate in Applied AI and Data Science (Grade: Excellent)",
     "organization": "MIT Professional Education", "location": "Cambridge, MA, USA",
     "start_year": 2025, "end_year": 2026, "description": "Cohort course."},

    # Experience
    {"id": nid(), "category": "experience", "title": "Research Scientist / Instructor II",
     "organization": "Henry Ford Health", "location": "Detroit, MI, USA",
     "start_year": 2022, "end_year": None,
     "description": "Developing retinal implants and classifying retinal ganglion cells for bionic vision. Electrochemical characterization and patch-clamp electrophysiology for implants."},
    {"id": nid(), "category": "experience", "title": "Visiting Scholar",
     "organization": "Wayne State University", "location": "Detroit, MI, USA",
     "start_year": 2021, "end_year": 2022, "description": ""},
    {"id": nid(), "category": "experience", "title": "Postdoctoral Researcher",
     "organization": "Henry Ford Health", "location": "Detroit, MI, USA",
     "start_year": 2020, "end_year": 2022, "description": "Bioelectronics — retinal implants."},
    {"id": nid(), "category": "experience", "title": "Postdoctoral Researcher",
     "organization": "Koç University", "location": "Istanbul, Turkey",
     "start_year": 2018, "end_year": 2020, "description": "Photovoltaic biointerfaces, photocapacitors, and quantum-dot bioelectronics."},
    {"id": nid(), "category": "experience", "title": "Research Associate II",
     "organization": "Shiv Nadar University", "location": "India",
     "start_year": 2017, "end_year": 2018, "description": ""},
    {"id": nid(), "category": "experience", "title": "Graduate Research Assistant",
     "organization": "Shiv Nadar University", "location": "India",
     "start_year": 2013, "end_year": 2017, "description": ""},
    {"id": nid(), "category": "experience", "title": "Senior Research Associate / Assistant Technical Manager",
     "organization": "Moser Baer India Limited", "location": "India",
     "start_year": 2007, "end_year": 2013, "description": "Industrial R&D on organic solar cells."},

    # Awards
    {"id": nid(), "category": "award", "title": "Henry Ford + MSU Neuroscience Seed Funding (Awarded)", "organization": "Henry Ford + MSU", "start_year": 2025},
    {"id": nid(), "category": "award", "title": "Alliance for Vision Research, Inc — Award", "organization": "Alliance for Vision Research, Inc", "start_year": 2025},
    {"id": nid(), "category": "award", "title": "The Pool of Siloam Project Fund (additional support)", "organization": "The Pool of Siloam Project Fund", "start_year": 2025},
    {"id": nid(), "category": "award", "title": "The Pool of Siloam Project Fund — research philanthropy fund", "organization": "In honor of George Guri Athanas Adams", "start_year": 2022, "end_year": 2025},
    {"id": nid(), "category": "award", "title": "Davidson Fellow for Entrepreneurs in Digital Health Innovation", "organization": "Davidson Fellows", "start_year": 2022, "end_year": 2023},
    {"id": nid(), "category": "award", "title": "Finalist — Science as Art competition", "organization": "MRS Spring Meeting & Exhibit", "start_year": 2019},
    {"id": nid(), "category": "award", "title": "International Financial Award (MRS USA)", "organization": "DST, Government of India", "start_year": 2017},
    {"id": nid(), "category": "award", "title": "International Financial Award (MRS Singapore)", "organization": "DST, Government of India", "start_year": 2015},
    {"id": nid(), "category": "award", "title": "University Scholarship", "organization": "Shiv Nadar University", "start_year": 2013, "end_year": 2017},
    {"id": nid(), "category": "award", "title": "Significant Contribution Award — Organic Solar Cells", "organization": "Moser Baer India Limited", "start_year": 2010},
    {"id": nid(), "category": "award", "title": "GATE Scholarship", "organization": "MHRD, Government of India", "start_year": 2005, "end_year": 2007},

    # Skills
    {"id": nid(), "category": "skill", "title": "Patch-clamp electrophysiology"},
    {"id": nid(), "category": "skill", "title": "Microfabrication — photomask / CAD / lift-off"},
    {"id": nid(), "category": "skill", "title": "Two-photon, confocal & time-resolved fluorescence microscopy"},
    {"id": nid(), "category": "skill", "title": "Photo-electrical stimulation rigs (built from first principles)"},
    {"id": nid(), "category": "skill", "title": "Electrochemical impedance spectroscopy"},
    {"id": nid(), "category": "skill", "title": "AI-enabled COMSOL Multiphysics simulation"},
    {"id": nid(), "category": "skill", "title": "Python · PyTorch · ODE / Hodgkin–Huxley modeling"},
    {"id": nid(), "category": "skill", "title": "Materials characterization — quantum dots, hydrogels, AFM/SEM/XRR"},
    {"id": nid(), "category": "skill", "title": "Cell biology — neuroblastoma models, functional assays, MTT cytotoxicity"},
]


LAB = {
    "name": "Bionic Vision & Bioelectronics Group",
    "description": (
        "Our group at Henry Ford Health works at the intersection of photovoltaic device "
        "engineering, retinal neuroscience, and AI-enabled multiphysics modeling. We develop "
        "retinal implants and classify retinal ganglion cells for bionic vision — combining "
        "patch-clamp electrophysiology, microfabrication, and computational modeling to push "
        "the state of the art in optical and electrical stimulation of vision implants."
    ),
    "location": "Henry Ford Health, Detroit, MI, USA",
    "equipment": [
        "Whole-cell patch-clamp electrophysiology rig",
        "Two-photon & confocal microscopy",
        "Time-resolved fluorescence microscopy",
        "Custom photo-electrical stimulation setups (built in-house)",
        "Electrochemical impedance spectroscopy & potentiostat",
        "Microfabrication: photomask / CAD, lift-off processing",
        "COMSOL Multiphysics workstation (AI-enabled)",
        "Cell-culture suite: neuroblastoma, MTT cytotoxicity, functional assays",
    ],
    "members": [
        {"name": "Shashi Bhushan Srivastava, Ph.D.", "role": "Principal Investigator / Research Scientist",
         "bio": "Research Scientist & Instructor II, Henry Ford Health.", "image_url": ""},
        {"name": "M. S. Mohammadiaria", "role": "Collaborator — Multiphysics & Metasurfaces",
         "bio": "Co-author on metasurface-assisted bioelectronics and polarization-modulated photostimulation.", "image_url": ""},
        {"name": "Daniel L. Rathbun, Ph.D.", "role": "Collaborator — Retinal Neuroscience",
         "bio": "Co-author, Henry Ford Health.", "image_url": ""},
    ],
    "collaborators": [
        "Henry Ford Health", "Wayne State University", "Michigan State University Neuroscience",
        "Koç University (Istanbul)", "Shiv Nadar University", "IIT Delhi",
    ],
    "image_url": "https://images.unsplash.com/photo-1579154204601-01588f351e67?crop=entropy&cs=srgb&fm=jpg&q=85&w=940",
}


POSTS = [
    {
        "id": nid(),
        "title": "Two oral presentations at SPIE Photonics West 2026",
        "slug": "spie-photonics-west-2026",
        "excerpt": "Photon–electron entanglement, synthetic time dilation, and curved time-quantum logic devices.",
        "body": (
            "Looking forward to presenting two talks at SPIE Photonics West 2026 in San Francisco:\n\n"
            "1) Photon–electron entanglement and synthetic time dilation in polarization-tuned metasurfaces.\n"
            "2) Towards curved time-quantum logic devices: photon-controlled electron teleportation on "
            "Gaussian acceleration platforms.\n\nDetails to follow."
        ),
        "cover_url": "https://images.pexels.com/photos/8442030/pexels-photo-8442030.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
        "tags": ["Conference", "SPIE", "Photonics"],
        "published_at": "2025-11-01T00:00:00+00:00",
    },
    {
        "id": nid(),
        "title": "New funding awarded: Henry Ford + MSU Neuroscience Seed",
        "slug": "henry-ford-msu-neuroscience-seed-2025",
        "excerpt": "Seed funding to advance polarization-controlled biointerfaces for neuronal stimulation.",
        "body": (
            "We are grateful to have been awarded Henry Ford + MSU Neuroscience seed funding for the 2025–2026 "
            "cycle, supporting our work on polarized-light-controlled excitonic and electrostatic biointerfaces "
            "for neuronal stimulation. Additional support from Alliance for Vision Research, Inc. and the Pool "
            "of Siloam Project Fund this year is deeply appreciated."
        ),
        "cover_url": "https://images.unsplash.com/photo-1511174511562-5f7f18b874f8?crop=entropy&cs=srgb&fm=jpg&q=85&w=940",
        "tags": ["Funding", "News"],
        "published_at": "2025-09-15T00:00:00+00:00",
    },
    {
        "id": nid(),
        "title": "Presented at The Eye and The Chip — 14th World Research Congress",
        "slug": "eye-and-the-chip-14-2025",
        "excerpt": "Poster on excitonic and electrostatic stimulation of cells via photovoltaic substrates.",
        "body": (
            "Presented our work on mechanistic insights into excitonic and electrostatic stimulation of cells "
            "by photovoltaic substrates and through light polarization modulation at The Eye and The Chip, 14th "
            "World Research Congress on Artificial Vision, Michigan, USA."
        ),
        "cover_url": "https://images.pexels.com/photos/9574397/pexels-photo-9574397.jpeg?auto=compress&cs=tinysrgb&dpr=2&h=650&w=940",
        "tags": ["Conference", "Talks"],
        "published_at": "2025-06-10T00:00:00+00:00",
    },
]


async def main():
    # Profile
    await db.profile.update_one({"_singleton": True}, {"$set": {**PROFILE, "_singleton": True}}, upsert=True)

    # Wipe and re-seed lists
    await db.research.delete_many({})
    if RESEARCH:
        await db.research.insert_many([{**r} for r in RESEARCH])

    await db.publications.delete_many({})
    if PUBLICATIONS:
        await db.publications.insert_many([{**p} for p in PUBLICATIONS])

    await db.cv.delete_many({})
    if CV:
        await db.cv.insert_many([{**c} for c in CV])

    await db.lab.update_one({"_singleton": True}, {"$set": {**LAB, "_singleton": True}}, upsert=True)

    await db.posts.delete_many({})
    if POSTS:
        await db.posts.insert_many([{**p} for p in POSTS])

    print(f"Done. Research: {len(RESEARCH)}, Publications: {len(PUBLICATIONS)}, CV: {len(CV)}, Posts: {len(POSTS)}.")
    client.close()


if __name__ == "__main__":
    asyncio.run(main())
