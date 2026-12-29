import numpy as np
import plotly.graph_objects as go
import streamlit as st


G = 9.81
RHO = 1.225


def hesapla(w, L, delta_deg, v_kmh, r_tek=0.31, oran=9.0, m=1500.0,
            h=0.50, arka_yuk=0.52, ivme=0.0, crr=0.012, cd=0.28,
            alan=2.2, verim=0.92, mu=0.9):
    """delta_deg > 0: sola viraj, < 0: sağa viraj. SI birimleri."""
    v = v_kmh / 3.6
    d = np.radians(abs(delta_deg))
    duz = d < 1e-6
    R = np.inf if duz else L / np.tan(d)
    if not duz and R <= w / 2:
        raise ValueError("Viraj yarıçapı iz genişliğinin yarısından büyük olmalı.")

    oran_ic = 1.0 if duz else (R - w / 2) / R
    oran_dis = 1.0 if duz else (R + w / 2) / R
    d_ic = 0.0 if duz else np.degrees(np.arctan(L / (R - w / 2)))
    d_dis = 0.0 if duz else np.degrees(np.arctan(L / (R + w / 2)))

    rpm = lambda vt: vt / (2 * np.pi * r_tek) * 60 * oran  # motor devri

    # Toplam tahrik kuvveti: atalet + yuvarlanma + hava direnci
    F = m * ivme
    if v > 0:
        F += m * G * crr + 0.5 * RHO * cd * alan * v ** 2
    T_teker = F * r_tek

    # Arka akstaki yanal yük transferi
    ay = 0.0 if duz else v ** 2 / R
    Fz = m * arka_yuk * G / 2
    dFz = m * arka_yuk * ay * h / w
    Fz_ic = max(Fz - dFz, 0.0)
    Fz_dis = 2 * Fz - Fz_ic
    pay_ic = Fz_ic / (2 * Fz)

    def motor_tork(t):  # sürüşte kayıp torku artırır, frenlemede azaltır
        return t / oran / verim if t >= 0 else t / oran * verim

    return dict(
        R=R, delta_ic=d_ic, delta_dis=d_dis,
        v_ic=v * oran_ic * 3.6, v_dis=v * oran_dis * 3.6,
        rpm_ic=rpm(v * oran_ic), rpm_dis=rpm(v * oran_dis),
        tork_ic=motor_tork(T_teker * pay_ic),
        tork_dis=motor_tork(T_teker * (1 - pay_ic)),
        ay=ay, Fz_ic=Fz_ic, Fz_dis=Fz_dis,
        kayma=ay > mu * G, teker_kalkar=dFz >= Fz,
    )


st.set_page_config(page_title="Elektronik Diferansiyel", layout="wide")
st.title("Çift motorlu EV elektronik diferansiyel simülatörü")

with st.sidebar:
    st.header("Araç")
    w = st.number_input("İz genişliği w (m)", 1.0, 2.5, 1.55, 0.05)
    L = st.number_input("Dingil mesafesi L (m)", 1.5, 4.0, 2.70, 0.05)
    with st.expander("Gelişmiş parametreler"):
        r_tek = st.number_input("Tekerlek yarıçapı (m)", 0.2, 0.5, 0.31, 0.01)
        oran = st.number_input("Redüktör oranı", 1.0, 20.0, 9.0, 0.5)
        m = st.number_input("Araç kütlesi (kg)", 300, 4000, 1500, 50)
        h = st.number_input("Ağırlık merkezi yüksekliği (m)", 0.2, 1.2, 0.50, 0.05)
        ivme = st.slider("İvme (m/s²)", -3.0, 4.0, 0.0, 0.1)
        mu = st.slider("Yol tutunma katsayısı μ", 0.1, 1.1, 0.9, 0.05)
    st.header("Sürüş")
    v = st.slider("Araç hızı v (km/h)", 0, 150, 30)
    mod = st.radio("Viraj girdisi", ["Direksiyon açısı", "Viraj yarıçapı"])
    if mod == "Direksiyon açısı":
        delta = st.slider("Ön teker açısı δ (°), + sol, − sağ", -35.0, 35.0, 15.0, 0.5)
    else:
        yon = st.radio("Yön", ["Sol", "Sağ"], horizontal=True)
        Rg = st.slider("Viraj yarıçapı R (m)", 4.0, 200.0, 15.0, 0.5)
        delta = float(np.degrees(np.arctan(L / Rg))) * (1 if yon == "Sol" else -1)

kw = dict(r_tek=r_tek, oran=oran, m=m, h=h, ivme=ivme, mu=mu)
s = hesapla(w, L, delta, v, **kw)
sol = delta >= 0

if s["kayma"]:
    st.error("Yanal ivme yol tutunmasını aşıyor: araç kayar. Hızı veya açıyı azaltın.")
if s["teker_kalkar"]:
    st.error("İç tekerleğin yükü sıfırlandı: devrilme riski.")

yaricap = "düz yol" if np.isinf(s["R"]) else f"{s['R']:.2f} m"
st.subheader(f"Viraj yarıçapı: {yaricap}, yanal ivme: {s['ay']:.2f} m/s²")

for col, ad, k in zip(st.columns(2), ["Sol motor", "Sağ motor"],
                      ["ic", "dis"] if sol else ["dis", "ic"]):
    with col:
        rol = "" if delta == 0 else (" (iç)" if k == "ic" else " (dış)")
        st.markdown(f"**{ad}{rol}**")
        st.metric("Devir", f"{s['rpm_' + k]:.0f} RPM")
        st.metric("Tork", f"{s['tork_' + k]:.1f} Nm")
        st.metric("Tekerlek hızı", f"{s['v_' + k]:.1f} km/h")


def kusbakisi():
    """Arka aks merkezi (0,0), araç +y yönüne bakar. Araç dönme merkezi etrafında döner."""
    duz = delta == 0
    cx = 0.0 if duz else (-1 if sol else 1) * s["R"]
    isaret = 1 if sol else -1
    aci_sol = 0 if duz else (s["delta_ic"] if sol else s["delta_dis"]) * isaret
    aci_sag = 0 if duz else (s["delta_dis"] if sol else s["delta_ic"]) * isaret
    tekerler = [(-w / 2, 0, 0), (w / 2, 0, 0), (-w / 2, L, aci_sol), (w / 2, L, aci_sag)]

    def kutu(x, y, a, bx=0.14, by=0.39):
        a = np.radians(a)
        p = np.array([[-bx, -by], [bx, -by], [bx, by], [-bx, by], [-bx, -by]])
        p = p @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
        return p + [x, y]

    sekiller = [np.array([[-w / 2, 0], [w / 2, 0], [w / 2, L], [-w / 2, L], [-w / 2, 0]])]
    sekiller += [kutu(*t) for t in tekerler]

    def cizgiler(t):
        out = []
        for i, p in enumerate(sekiller):
            if duz:
                q = p + [0, t * 8]
            else:
                a = t * min(8 / s["R"], np.pi) * isaret
                rot = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])
                q = (p - [cx, 0]) @ rot.T + [cx, 0]
            out.append(go.Scatter(x=q[:, 0], y=q[:, 1], mode="lines",
                                  fill="toself" if i else None,
                                  line=dict(color="#e4572e" if i else "#2d7dd2", width=2)))
        return out

    fig = go.Figure(cizgiler(0))
    for x, ad in [(-w / 2, "sol tekerlek yolu"), (w / 2, "sağ tekerlek yolu")]:
        if duz:
            px, py = np.array([x, x]), np.array([0, 8])
        else:
            r = abs(x - cx)
            a = np.linspace(0, min(8 / s["R"], np.pi), 60)
            px, py = cx + isaret * r * np.cos(a), r * np.sin(a)
        fig.add_scatter(x=px, y=py, mode="lines", name=ad, line=dict(dash="dot"))
    fig.frames = [go.Frame(data=cizgiler(t), traces=list(range(5)))
                  for t in np.linspace(0, 1, 30)]
    for i in range(5):
        fig.data[i].showlegend = False
    yari = L + 9
    fig.update_layout(
        height=520, margin=dict(l=0, r=0, t=30, b=0),
        xaxis=dict(range=[-yari / 1.3, yari / 1.3]),
        yaxis=dict(range=[-2, yari], scaleanchor="x"),
        legend=dict(orientation="h"),
        updatemenus=[dict(type="buttons", x=0, y=1.08, xanchor="left", buttons=[
            dict(label="Oynat", method="animate",
                 args=[None, {"frame": {"duration": 60}, "fromcurrent": False,
                              "transition": {"duration": 0}}])])])
    return fig


st.subheader("Kuşbakışı simülasyon")
st.plotly_chart(kusbakisi())

acilar = np.linspace(0, 35, 71)
veri = [hesapla(w, L, a, v, **kw) for a in acilar]
for baslik, anahtar, birim in [("Direksiyon açısına göre motor devri", "rpm", "RPM"),
                               ("Direksiyon açısına göre motor torku", "tork", "Nm")]:
    fig = go.Figure()
    for k, ad in [("ic", "İç motor"), ("dis", "Dış motor")]:
        fig.add_scatter(x=acilar, y=[d[f"{anahtar}_{k}"] for d in veri], name=ad)
    fig.add_vline(x=abs(delta), line_dash="dash")
    fig.update_layout(title=baslik, xaxis_title="δ (°)", yaxis_title=birim,
                      legend=dict(orientation="h"))
    st.plotly_chart(fig)
