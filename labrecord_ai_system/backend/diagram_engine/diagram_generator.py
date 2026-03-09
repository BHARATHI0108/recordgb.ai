from graphviz import Digraph

def generate_flowchart():

    dot = Digraph()

    dot.node("A", "Start")
    dot.node("B", "Input")
    dot.node("C", "Process")
    dot.node("D", "Output")
    dot.node("E", "Stop")

    dot.edges(["AB", "BC", "CD", "DE"])

    path = "storage/diagrams/flowchart"

    dot.render(path, format="png")

    return path + ".png"