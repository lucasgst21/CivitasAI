import streamlit as st
from simulacao import CivModel
import matplotlib.pyplot as plt

if "model" not in st.session_state:
    st.session_state.model = CivModel(50, 20, 20)

st.title("Simulação - Motor de Civilizações")

if st.button("Avançar 1 passo"):
    st.session_state.model.step()

model = st.session_state.model
grid = model.grid

fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xticks(range(grid.width))
ax.set_yticks(range(grid.height))
ax.grid(True)

# Pintar recursos
for y in range(grid.height):
    for x in range(grid.width):
        if model.resources[y][x] == 1:
            ax.fill_between([x, x+1], y, y+1, color="lightgreen", alpha=0.3)

# Desenhar agentes
for agent in model.schedule.agents:
    x, y = agent.pos
    ax.plot(x + 0.5, y + 0.5, "o", color=agent.color)

st.pyplot(fig)

# Sidebar: Status e Eventos
with st.sidebar:
    st.header("Status dos Agentes")
    for agent in model.schedule.agents:
        st.write(f"Agente {agent.unique_id}: passos={agent.steps_taken}, pos={agent.pos}")

    st.header("📜 Eventos Recentes")
    for event in reversed(model.event_log):
        st.write(event)
