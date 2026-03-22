import networkx as nx

G = nx.DiGraph()

def build_graph():
    G.add_edge("Customer", "Order")
    G.add_edge("Order", "Delivery")
    G.add_edge("Delivery", "Invoice")
    G.add_edge("Invoice", "Payment")

def get_graph():
    return {
        "nodes": [
            {"id": "Customer", "group": 1},
            {"id": "Order", "group": 2},
            {"id": "Delivery", "group": 3},
            {"id": "Invoice", "group": 4},
            {"id": "Payment", "group": 5}
        ],
        "links": [
            {"source": "Customer", "target": "Order"},
            {"source": "Order", "target": "Delivery"},
            {"source": "Delivery", "target": "Invoice"},
            {"source": "Invoice", "target": "Payment"}
        ]
    }
