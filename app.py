from fractions import Fraction
from itertools import combinations
import numpy as np
import plotly.graph_objects as go
import streamlit as st
from scripts.sphere_family_real_demo import Sphere3, sphere_intersection, sample_circle_octants
from scripts.sphere_quantization import radial_shell, lqg_area_spectrum, spin_magnetic_spectrum, fuzzy_sphere, fuzzy_sphere_audit, fuzzy_laplacian_spectrum, rotor_energy_spectrum

st.set_page_config(page_title="Sphere Lab", page_icon="◉", layout="wide")
st.title("Sphere Lab")
st.caption("Laboratorio interattivo per famiglie di sfere, degenerazioni e quantizzazione.")
st.warning("Prototipo scientifico: dati algebrici razionali esatti; grafici, campionamenti e audit matriciali numerici. Lo spettro LQG è un'opzione teorica, non una conseguenza universale della geometria classica.")

def Q(s):
    return Fraction(s.strip())

def figure(spheres, sections):
    fig = go.Figure()
    colors = ["#4C78A8", "#F58518", "#54A24B", "#B279A2", "#E45756", "#72B7B2"]
    u, v = np.linspace(0, 2*np.pi, 48), np.linspace(0, np.pi, 28)
    for k, s in enumerate(spheres):
        cx, cy, cz = map(float, s.center); r = float(s.radius)
        x = cx + r*np.outer(np.cos(u), np.sin(v))
        y = cy + r*np.outer(np.sin(u), np.sin(v))
        z = cz + r*np.outer(np.ones_like(u), np.cos(v))
        fig.add_trace(go.Surface(x=x, y=y, z=z, opacity=.28, showscale=False, name=s.name,
            colorscale=[[0, colors[k % len(colors)]], [1, colors[k % len(colors)]]]))
    for section, label in sections:
        if section.classification != "circle": continue
        n = np.array([float(t) for t in section.normal]); n /= np.linalg.norm(n)
        h = np.array([1.,0.,0.]) if abs(n[0]) < .8 else np.array([0.,1.,0.])
        e1 = np.cross(n,h); e1 /= np.linalg.norm(e1); e2 = np.cross(n,e1)
        c = np.array([float(t) for t in section.center]); r = np.sqrt(float(section.radius_squared))
        t = np.linspace(0,2*np.pi,240); p = c[:,None] + r*(e1[:,None]*np.cos(t)+e2[:,None]*np.sin(t))
        fig.add_trace(go.Scatter3d(x=p[0],y=p[1],z=p[2],mode="lines",name=label,line=dict(width=7,color="#111111")))
    fig.update_layout(height=600, scene=dict(aspectmode="data",xaxis_title="x",yaxis_title="y",zaxis_title="z"))
    return fig

geo, geomq, opq = st.tabs(["Geometria", "Quantizzazione geometrica", "Quantizzazione operatoriale"])
with geo:
    st.subheader("Intersezione immediata: basta un numero")
    st.write("Inserisci la distanza d tra i centri di due sfere unitarie. Il grafico e la classificazione si aggiornano automaticamente.")
    d_text = st.text_input("Numero d (anche frazione, per esempio 3/2)", "1")
    try:
        d = Q(d_text)
        if d < 0:
            st.error("La distanza d deve essere non negativa.")
        else:
            unit_spheres = [
                Sphere3((Fraction(0), Fraction(0), Fraction(0)), Fraction(1), "Sfera A"),
                Sphere3((d, Fraction(0), Fraction(0)), Fraction(1), "Sfera B"),
            ]
            section = sphere_intersection(unit_spheres[0], unit_spheres[1])
            st.plotly_chart(figure(unit_spheres, [(section, "Circonferenza d'intersezione")]), use_container_width=True)
            st.metric("Classificazione esatta", section.classification.upper())
            if section.classification == "circle":
                st.write("Centro della circonferenza:", tuple(map(str, section.center)))
                st.write("Raggio al quadrato:", str(section.radius_squared))
                st.write("Raggio:", f"√({section.radius_squared})")
                st.success("Le due sfere si intersecano lungo una circonferenza.")
            elif section.classification == "tangent":
                st.info("Le sfere sono tangenti: l'intersezione è un solo punto.")
            elif section.classification == "coincident":
                st.info("Le sfere coincidono: ogni punto della superficie è comune.")
            elif section.classification == "empty":
                st.info("Le superfici non hanno punti reali in comune.")
            else:
                st.info("Caso degenere: sfere concentriche distinte.")
            st.caption("Per due sfere di raggio 1: 0 < d < 2 dà una circonferenza; d = 2 una tangenza; d > 2 nessuna intersezione reale. d = 0 dà sfere coincidenti.")
    except Exception as e:
        st.error("Inserisci un numero valido (intero, decimale o frazione): %s" % e)

    st.divider()
    st.subheader("Famiglia di sfere: configurazione completa")
    st.write("Coordinate e raggi accettano interi, decimali o frazioni, ad esempio 1/2.")
    n = st.slider("Numero di sfere", 2, 6, 3)
    defaults = [("0","0","0","1"),("1","0","0","1"),("0","1","0","1")]
    spheres = []
    cols = st.columns(3)
    for i in range(n):
        with cols[i%3]:
            st.markdown("**Sfera %d**" % (i+1))
            d0 = defaults[i] if i < len(defaults) else (str(i),"0","0","1")
            name = st.text_input("Nome", "Sfera %d" % (i+1), key="nm%d"%i)
            x = st.text_input("Centro x", d0[0], key="cx%d"%i)
            y = st.text_input("Centro y", d0[1], key="cy%d"%i)
            z = st.text_input("Centro z", d0[2], key="cz%d"%i)
            r = st.text_input("Raggio", d0[3], key="rr%d"%i)
            try: spheres.append(Sphere3((Q(x),Q(y),Q(z)),Q(r),name))
            except Exception as e: st.error("%s: %s"%(name,e))
    if len(spheres) == n:
        sections = []
        st.markdown("#### Classificazione esatta delle intersezioni a coppie")
        for a,b in combinations(spheres,2):
            s = sphere_intersection(a,b); sections.append((s,a.name+" / "+b.name))
            with st.expander("%s ∩ %s: %s"%(a.name,b.name,s.classification),expanded=True):
                st.write("Centro:",tuple(map(str,s.center)))
                st.write("Normale:",tuple(map(str,s.normal)))
                st.write("Raggio al quadrato:",str(s.radius_squared))
                if s.classification == "circle":
                    audit = sample_circle_octants(s,8192)
                    st.write("Ottanti con testimoni campionati:",", ".join(audit.octants_found) or "nessuno")
                    st.caption("Testimoni numerici, non certificazione esaustiva.")
                elif s.classification == "tangent": st.info("Contatto tangenziale degenere.")
                elif s.classification == "empty": st.info("Intersezione reale vuota.")
                elif s.classification == "coincident": st.info("Sfere coincidenti: intersezione bidimensionale.")
                else: st.info("Sfere concentriche distinte: intersezione vuota.")
        st.plotly_chart(figure(spheres,sections),use_container_width=True)
        st.caption("La classificazione delle sezioni è esatta su Q; il rendering 3D è numerico.")

with geomq:
    st.subheader("Gusci radiali e spettro di area")
    n = st.number_input("Indice radiale n",min_value=0,max_value=100000,value=3)
    ell = st.text_input("Unità di lunghezza ℓ","1/10")
    lp = st.text_input("Lunghezza di Planck ℓP (unità del modello)","1/100")
    gamma = st.text_input("Parametro γ","1/2")
    j = st.selectbox("Spin j",["0","1/2","1","3/2","2","5/2","3"],index=2)
    try:
        st.metric("Raggio del guscio rₙ",str(radial_shell(int(n),Q(ell))))
        pref, rad = lqg_area_spectrum(Q(j),Q(gamma),Q(lp))
        st.latex(r"A_j = 8\pi\gamma\ell_P^2\sqrt{j(j+1)}")
        st.write("Prefattore esatto di π:",str(pref))
        st.write("Radicando esatto:",str(rad))
        st.write("Etichette magnetiche:",", ".join(map(str,spin_magnetic_spectrum(Q(j)))))
        st.caption("La radice resta simbolica; l'interpretazione LQG è condizionale al modello adottato.")
    except Exception as e: st.error("Parametri non validi: %s"%e)

with opq:
    st.subheader("Fuzzy sphere")
    c1,c2 = st.columns(2)
    with c1: j = st.selectbox("Spin j",["0","1/2","1","3/2","2","5/2","3"],index=2,key="opspin")
    with c2: R = st.number_input("Raggio R",min_value=0.0,value=1.0,step=.1)
    try:
        model = fuzzy_sphere(Q(j),R); audit = fuzzy_sphere_audit(model)
        st.metric("Dimensione matriciale 2j+1",model.dimension)
        st.write("Classificazione:",model.classification)
        st.write("Audit operatoriale:",audit["status"])
        if audit["status"] == "DEGENERATE_POINT": st.info("j=0 oppure R=0: punto degenere.")
        else: st.json({k:v for k,v in audit.items() if k!="status"})
        st.markdown("**Spettro del Laplaciano fuzzy**")
        st.dataframe([{"l":v["l"],"autovalore":str(v["eigenvalue"]),"molteplicità":v["multiplicity"]} for v in fuzzy_laplacian_spectrum(Q(j))],use_container_width=True,hide_index=True)
        st.markdown("**Spettro del rotore (ℏ=I=1)**")
        st.dataframe([{"l":v["l"],"energia":str(v["energy"]),"molteplicità":v["multiplicity"]} for v in rotor_energy_spectrum(Q(j))],use_container_width=True,hide_index=True)
    except Exception as e: st.error("Parametri non validi: %s"%e)

st.divider()
st.caption("Nessuna identificazione automatica tra indice radiale n e spin j. I due schemi sono mantenuti distinti.")
