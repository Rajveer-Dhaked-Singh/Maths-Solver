from langgraph.graph import (
    StateGraph,
    START,
    END
)

from state.Math_State import (
    MathState
)

from nodes.sympy_solver import (
    sympy_quadratic_solver
)

from nodes.classifier import (
    classify_problem
)

# Fixed import: router is at root level
from graph.router import (
    math_router
)

from nodes.calculus import (
    calculus_solver
)

from nodes.matrix import (
    matrix_solver
)

from nodes.statistics import (
    statistics_solver
)

from nodes.unknown import (
    unknown_solver
)


# ---------------------------------------------------
# CREATE GRAPH
# ---------------------------------------------------

graph = StateGraph(
    MathState
)

# ---------------------------------------------------
# ADD NODES
# ---------------------------------------------------

graph.add_node(
    "classifier",
    classify_problem
)

graph.add_node(
    "quadratic_solver",
    sympy_quadratic_solver
)

graph.add_node(
    "calculus_solver",
    calculus_solver
)

graph.add_node(
    "matrix_solver",
    matrix_solver
)

graph.add_node(
    "statistics_solver",
    statistics_solver
)

# NEW node for unknown problem types
graph.add_node(
    "unknown_solver",
    unknown_solver
)


# ---------------------------------------------------
# START EDGE
# ---------------------------------------------------

graph.add_edge(
    START,
    "classifier"
)

# ---------------------------------------------------
# CONDITIONAL ROUTING
# ---------------------------------------------------

graph.add_conditional_edges(
    "classifier",
    math_router
)

# ---------------------------------------------------
# END EDGES
# ---------------------------------------------------

graph.add_edge(
    "quadratic_solver",
    END
)

graph.add_edge(
    "calculus_solver",
    END
)

graph.add_edge(
    "matrix_solver",
    END
)

graph.add_edge(
    "statistics_solver",
    END
)

graph.add_edge(
    "unknown_solver",
    END
)


# ---------------------------------------------------
# COMPILE
# ---------------------------------------------------

workflow = graph.compile()