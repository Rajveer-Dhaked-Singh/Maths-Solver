from sympy import (
    Matrix,
    sympify
)


# ---------------------------------------------------
# PARSER
# ---------------------------------------------------

def parse_matrix(matrix_string):

    matrix_data = sympify(
        matrix_string
    )

    return Matrix(matrix_data)


# ---------------------------------------------------
# OPERATIONS
# ---------------------------------------------------

def determinant_solver(matrix_string):

    matrix = parse_matrix(
        matrix_string
    )

    return matrix.det()


def inverse_solver(matrix_string):

    matrix = parse_matrix(
        matrix_string
    )

    return matrix.inv()


def transpose_solver(matrix_string):

    matrix = parse_matrix(
        matrix_string
    )

    return matrix.T


def eigen_solver(matrix_string):

    matrix = parse_matrix(
        matrix_string
    )

    return matrix.eigenvals()


def multiplication_solver(
    matrix1,
    matrix2
):

    m1 = parse_matrix(matrix1)

    m2 = parse_matrix(matrix2)

    return m1 * m2


# ---------------------------------------------------
# MAIN MATRIX SOLVER
# ---------------------------------------------------

def matrix_solver(state):

    query = state["user_input"]

    query_lower = query.lower()

    try:

        # -----------------------------------------
        # DETERMINANT
        # -----------------------------------------

        if query_lower.startswith(
            "determinant"
        ):

            matrix_string = (
                query
                .replace("determinant", "")
                .strip()
            )

            result = determinant_solver(
                matrix_string
            )

            steps = [

                f"Parsed matrix: {matrix_string}",

                "Applied determinant computation",

                f"Determinant = {result}"
            ]

            return {

                "result":
                f"Determinant: {result}",

                "steps": steps
            }

        # -----------------------------------------
        # INVERSE
        # -----------------------------------------

        elif query_lower.startswith(
            "inverse"
        ):

            matrix_string = (
                query
                .replace("inverse", "")
                .strip()
            )

            result = inverse_solver(
                matrix_string
            )

            steps = [

                f"Parsed matrix: {matrix_string}",

                "Computed matrix inverse",

                f"Inverse = {result}"
            ]

            return {

                "result":
                f"Inverse:\n{result}",

                "steps": steps
            }

        # -----------------------------------------
        # TRANSPOSE
        # -----------------------------------------

        elif query_lower.startswith(
            "transpose"
        ):

            matrix_string = (
                query
                .replace("transpose", "")
                .strip()
            )

            result = transpose_solver(
                matrix_string
            )

            steps = [

                f"Parsed matrix: {matrix_string}",

                "Swapped rows and columns",

                f"Transpose = {result}"
            ]

            return {

                "result":
                f"Transpose:\n{result}",

                "steps": steps
            }

        # -----------------------------------------
        # EIGENVALUES
        # -----------------------------------------

        elif query_lower.startswith(
            "eigen"
        ):

            matrix_string = (
                query
                .replace("eigenvalues", "")
                .replace("eigen", "")
                .strip()
            )

            result = eigen_solver(
                matrix_string
            )

            steps = [

                f"Parsed matrix: {matrix_string}",

                "Computed characteristic polynomial",

                "Solved eigenvalue equation",

                f"Eigenvalues = {result}"
            ]

            return {

                "result":
                f"Eigenvalues:\n{result}",

                "steps": steps
            }

        # -----------------------------------------
        # MULTIPLICATION
        # -----------------------------------------

        elif query_lower.startswith(
            "multiply"
        ):

            content = (
                query
                .replace("multiply", "")
                .strip()
            )

            matrices = content.split(";")

            matrix1 = matrices[0]

            matrix2 = matrices[1]

            result = multiplication_solver(
                matrix1,
                matrix2
            )

            steps = [

                f"Parsed matrix A: {matrix1}",

                f"Parsed matrix B: {matrix2}",

                "Applied matrix multiplication",

                f"Result = {result}"
            ]

            return {

                "result":
                f"Multiplication Result:\n{result}",

                "steps": steps
            }

        # -----------------------------------------
        # UNKNOWN
        # -----------------------------------------

        else:

            return {

                "result":
                "Unknown matrix operation"
            }

    except Exception as e:

        return {

            "error":
            str(e)
        }