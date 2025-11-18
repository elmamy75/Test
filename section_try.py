import pandas as pd
from dataclasses import dataclass
from typing import Optional


@dataclass
class Section:
    name: str
    paroi: Optional[int]
    symetrie: Optional[int]
    depth: Optional[float]
    width: Optional[float]
    thickness: Optional[float]
    web_thickness: Optional[float]
    flange_thickness: Optional[float]
    inner_fillet_radius: Optional[float]
    outer_fillet_radius: Optional[float]
    cross_section_area: Optional[float]
    moment_of_inertia: Optional[float]
    product_second_moment_of_area: Optional[float]
    governing_radius_gyration_1: Optional[float]
    governing_radius_gyration_2: Optional[float]
    torsional_constant: Optional[float]
    statical_moment_area_1: Optional[float]
    statical_moment_area_2: Optional[float]
    core_area: Optional[float]
    b_sur_t_RCCM: Optional[float]
    d_sur_t_RCCM: Optional[float]


def read_sec_DB(nom_section: str, chemin: str) -> Optional[Section]:
    onglet = "Caractéristiques géométrique"

    df = pd.read_excel(chemin, sheet_name=onglet, header=0)
    df.columns = df.columns.str.replace('\n', ' ').str.strip()
    df = df.replace('-', pd.NA)
    df = df.dropna(subset=["Section"])

    
    df["Section_clean"] = df["Section"].astype(str).str.strip().str.upper()
    nom_clean = nom_section.strip().upper()
    ligne = df[df["Section_clean"] == nom_clean]

    if ligne.empty:
        raise ValueError(f"La section '{nom_section}' est introuvable dans le fichier.")

    ligne = ligne.iloc[0]

    def get_num(col, as_type=float):
        val = pd.to_numeric(ligne[col], errors="coerce")
        return as_type(val) if pd.notna(val) else None

    return Section(
        name=ligne["Section"],
        paroi=get_num("Paroi", int),
        symetrie=get_num("Symétrie", int),
        depth=get_num("Depth"),
        width=get_num("Width"),
        thickness=get_num("Thickness"),
        web_thickness=get_num("Web thickness"),
        flange_thickness=get_num("Flange Thickness"),
        inner_fillet_radius=get_num("Inner fillet radius"),
        outer_fillet_radius=get_num("Outer fillet radius"),
        cross_section_area=get_num("Cross-section area"),
        moment_of_inertia=get_num("Moment of inertia"),
        product_second_moment_of_area=get_num("Product second moment of area"),
        governing_radius_gyration_1=get_num("Governing radius of gyration"),
        governing_radius_gyration_2=get_num("Governing radius of gyration.1"),
        torsional_constant=get_num("Torsional constant"),
        statical_moment_area_1=get_num("Statical moment of area"),
        statical_moment_area_2=get_num("Statical moment of area.1"),
        core_area=get_num("Core area"),
        b_sur_t_RCCM=get_num("b/t au sens du RCC-M"),
        d_sur_t_RCCM=get_num("d/t au sens du RCC6M")
    )


# ============================================== TEST SECTION ===========================
nom_section = "IPE 100"

version_logiciel = "RSTAB 7"


chemin = "C:/Users/ElmamyMAHMOUDI/Downloads/Calixte/BDD_sections.xlsx"

try:
    section = read_sec_DB(nom_section=nom_section, chemin=chemin)
    print(section)
except Exception as e:
    print("Une erreur est survenue lors de la lecture :", e)
