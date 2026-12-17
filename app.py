from flask import Flask, render_template, request, jsonify
from datetime import datetime
import os

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-this-before-deployment")

PROFILE = {
    "name": "Henil Upadhyay",
    "role": "GIS Project Manager",
    "location": "Lucknow, Uttar Pradesh, India",
    "email": "henilu52@gmail.com",
    "phone": "+91 8866497105",
    "linkedin": "https://www.linkedin.com/in/henil-upadhyay-2820a0100/",
    "summary": (
        "Strategic GIS professional with 7+ years of experience in geospatial technologies, "
        "cadastral mapping, spatial databases and government modernization initiatives. "
        "Certified NAKSHA Master Trainer with experience leading multidisciplinary teams, "
        "building WebGIS workflows and delivering large-scale land information solutions."
    ),
}
EXPERIENCE = [
    {"role":"Project Manager GIS","company":"NetCreativeMind Solutions Private Limited","period":"Jan 2026 – Present","location":"Client: Board of Revenue, Lucknow","points":[
        "Led cadastral mapping and georeferencing programmes covering 5 crore+ land parcels across villages and districts.",
        "Supervised survey, GIS and digitization teams using RTK/CORS, satellite imagery and field verification.",
        "Designed and managed PostGIS/QGIS spatial databases, improving land-record storage, retrieval and update efficiency by 40%.",
        "Implemented topology rules, QA/QC and automated validation workflows, reducing mapping errors by 30–35%.",
        "Coordinated with government stakeholders for approvals, compliance and reporting."
    ]},
    {"role":"Senior GIS Analyst","company":"Nippon Data Systems Ltd., Noida","period":"Nov 2022 – Dec 2025","location":"Client: Board of Revenue, Lucknow","points":[
        "Led technical operations for Uttar Pradesh’s NAKSHA (DoLR) project under the Ministry of Rural Development.",
        "Certified Master Trainer through NIGST and LBSNAA; trained 270+ government officials in GIS and spatial-data workflows.",
        "Supervised GIS teams and cadastral data integration with rigorous QA/QC.",
        "Developed geospatial web services using GeoServer and PostGIS for land-record visualization.",
        "Integrated drone and LiDAR datasets for 3D terrain and urban analysis; georeferenced villages using 0.5 m Cartosat imagery."
    ]},
    {"role":"GIS Engineer","company":"Multimantech International Pvt. Ltd., Ahmedabad","period":"May 2021 – Nov 2022","points":[
        "Standardized geospatial data for infrastructure projects using QGIS and ArcGIS Pro.",
        "Performed spatial analysis, network modelling and thematic mapping for municipal planning.",
        "Implemented workflows for updating, validating and archiving GIS datasets."
    ]},
    {"role":"GIS Coordinator / Consultant","company":"Action for Social Advancement, Bhopal","period":"Oct 2020 – Apr 2021","points":[
        "Developed GIS-based Natural Resource Management and MGNREGA worksite plans for rural India.",
        "Used topographic and contour data to prepare geo-plans for Gram Panchayats."
    ]},
    {"role":"GIS Engineer","company":"Mascon Multiservices & Consultants Pvt. Ltd., Vadodara","period":"May 2018 – Oct 2020","points":[
        "Created cadastral GIS datasets for IOCL, BPCL and Surat Water Supply projects.",
        "Integrated land-acquisition data with ownership, taxation and payment information in spatial formats.",
        "Delivered GIS data and documentation for government and infrastructure clients."
    ]},
]
PROJECTS = [
    ("NAKSHA – DoLR Initiative","National land-record modernization pilot; GIS operations, training, cadastral workflows and spatial-data quality."),
    ("Uttar Pradesh Cadastral Georeferencing","Large-scale village cadastral map georeferencing and land-information data integration."),
    ("AMC Master Plan","GIS planning and spatial analysis support for Ahmedabad Municipal Corporation."),
    ("MGNREGA GIS Planning","Natural-resource management and rural worksite planning with Action for Social Advancement."),
    ("Surat Water Supply GIS","Utility and spatial-data support for Surat municipal water-supply work."),
    ("BPCL Pipeline GIS Model","Pipeline GIS modelling and spatial-data preparation for Bharat Petroleum."),
    ("IOCL Cadastral GIS","Cadastral GIS datasets and land-information integration for Indian Oil."),
    ("Gamthan GIS","GIS support for Gujarat State Government initiatives."),
]
SKILLS = {
    "GIS & Mapping":["QGIS","ArcGIS / ArcMap","Global Mapper","AutoCAD","Cartography","Graphical Model Builder"],
    "Geospatial Infrastructure":["GeoServer","WebGIS","PostgreSQL","PostGIS","SQL","WMS / WFS"],
    "Earth Observation & Survey":["Remote Sensing","Satellite Imagery","Drone Survey","LiDAR","GNSS Rover","RTK / CORS"],
    "Automation & Data":["Python","HTML","Spatial QA/QC","Data Management","GeoJSON","Workflow Automation"],
}
CERTIFICATIONS = [
    "Master Trainer – NAKSHA (DoLR), NIGST Hyderabad & LBSNAA Mussoorie (2025)",
    "First Rank – M.Sc. Geoinformatics, Certificate of Appreciation (2018)",
    "IIRS – Remote Sensing and Digital Image Analysis (2017)",
    "IIRS – GIS and Global Navigation Satellite System (2017)",
    "IIRS – Hyperspectral Remote Sensing and its Applications (2017)",
    "IIRS – UAV Remote Sensing and Applications (2017)",
    "IIRS – Basics of Remote Sensing, GIS and GNSS (2016–2017)",
    "ESRI ArcMap 10.5 & Mobile GIS Conference – Geo Vision (2016)",
    "Certificate Course on Computer Concepts (2011)",
]

@app.route("/")
def home():
    return render_template("index.html", profile=PROFILE, experience=EXPERIENCE,
                           projects=PROJECTS, skills=SKILLS, certifications=CERTIFICATIONS,
                           year=datetime.now().year)

@app.route("/contact", methods=["POST"])
def contact():
    # Static portfolio: do not store personal messages or pretend an email was sent.
    data = request.get_json(silent=True) or {}
    name, email, message = (data.get(k, "").strip() for k in ("name","email","message"))
    if not name or not email or not message:
        return jsonify(ok=False, message="Please complete all fields."), 400
    if len(message) > 3000 or len(name) > 100 or len(email) > 254:
        return jsonify(ok=False, message="Please shorten the submitted details."), 400
    return jsonify(ok=True, mailto=f"mailto:{PROFILE['email']}?subject=Portfolio%20enquiry&body=" +
                    __import__("urllib.parse").parse.quote(f"Name: {name}\\nEmail: {email}\\n\\n{message}"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=True)
