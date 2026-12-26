"""Squelette minimal d'un agent avec boucle d'action simple."""

class SimpleAgent:
    def __init__(self, name: str):
        self.name = name

    def run(self, task: str) -> str:
        return f"[{self.name}] Tâche reçue : {task}"

if __name__ == "__main__":
    agent = SimpleAgent("MusaAgent")
    print(agent.run("Tester la structure du dépôt ai-agents-lab"))
