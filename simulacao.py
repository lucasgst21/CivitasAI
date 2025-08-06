from mesa import Agent, Model
from mesa.time import RandomActivation
from mesa.space import MultiGrid
from mesa.datacollection import DataCollector
import random

class CivAgent(Agent):
    def __init__(self, unique_id, model):
        super().__init__(unique_id, model)
        self.steps_taken = 0
        self.color = random.choice(["blue", "red", "green", "purple", "orange"])
        self.relations = {}  # Relações com outros agentes

    def step(self):
        # Movimento aleatório
        possible_steps = self.model.grid.get_neighborhood(
            self.pos, moore=True, include_center=False
        )
        new_position = self.random.choice(possible_steps)
        self.model.grid.move_agent(self, new_position)
        self.steps_taken += 1

class CivModel(Model):
    def __init__(self, N, width, height):
        super().__init__()
        self.num_agents = N
        self.grid = MultiGrid(width, height, True)
        self.schedule = RandomActivation(self)
        self.datacollector = DataCollector()
        self.event_log = []  # Log de eventos sociais
        
        # Criar agentes
        for i in range(self.num_agents):
            a = CivAgent(i, self)
            self.schedule.add(a)
            x = self.random.randrange(self.grid.width)
            y = self.random.randrange(self.grid.height)
            self.grid.place_agent(a, (x, y))
        
        # Criar mapa de recursos
        self.resources = [[random.choice([0, 1]) for _ in range(width)] for _ in range(height)]

    def step(self):
        self.datacollector.collect(self)
        self.schedule.step()
        self.handle_interactions()

    def handle_interactions(self):
        """Detecta agentes na mesma célula e registra interações."""
        for cell in self.grid.coord_iter():
            cell_content, x, y = cell
            if len(cell_content) > 1:
                agents_here = list(cell_content)
                for i in range(len(agents_here)):
                    for j in range(i + 1, len(agents_here)):
                        a1, a2 = agents_here[i], agents_here[j]
                        if random.random() < 0.5:
                            event = f"🤝 Agente {a1.unique_id} fez aliança com {a2.unique_id}"
                            a1.relations[a2.unique_id] = "amigo"
                            a2.relations[a1.unique_id] = "amigo"
                        else:
                            event = f"⚔️ Agente {a1.unique_id} entrou em conflito com {a2.unique_id}"
                            a1.relations[a2.unique_id] = "inimigo"
                            a2.relations[a1.unique_id] = "inimigo"
                        self.event_log.append(event)
                        if len(self.event_log) > 10:
                            self.event_log.pop(0)  # Mantém só últimos 10 eventos
