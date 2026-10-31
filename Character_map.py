"""
import networkx as nx
import matplotlib.pyplot as plt

relationships = [
    ("Kyra","Luna", "sisters"),
    ("Kyra", "Naomi", "enemies"),
]
print("New relationship?")
while True:
    done = input("are you finished making characters (yes or no)? - watch your spelling ")
    if done.lower() == "yes":
        break
    person1= input("Who's it gunna be? : ")
    person2 = input("Another! : ")
    relation = input("So... how do they know eachother? :")
    relationships.append((person1, person2, relation))

G = nx.Graph()

for person1, person2, relation in relationships:
    G.add_edge(person1,person2, label=relation)

positions = nx.spring_layout(G, seed=1)
nx.draw(G, positions, with_labels=True)

labels = nx.get_edge_attributes(G,"label")
nx.draw_networkx_edge_labels(G,positions, edge_labels = labels)
plt.show()
"""
import json
import networkx as nx
import matplotlib.pyplot as plt

try:
    with open("relationships.json", "r") as file:
        relationships = json.load(file)
except FileNotFoundError:
    relationships = []

print("Let's add some relationships!")

while True:
    done = input("Are you finished adding characters? (yes/no): ")
    if done.lower() == "yes":
        break

    person1 = input("Who's it gunna be? : ")
    person2 = input("Another! : ")
    relation = input("So... how do they know eachother? : ")
    relationships.append((person1, person2, relation))

with open("relationships.json", "w") as file:
    json.dump(relationships, file)

G = nx.Graph()

for person1, person2, relation in relationships:
    G.add_edge(person1, person2, label=relation)

positions = nx.spring_layout(G, seed=1)
nx.draw(G, positions, with_labels=True)

labels = nx.get_edge_attributes(G, "label")
nx.draw_networkx_edge_labels(G, positions, edge_labels=labels)

plt.show()