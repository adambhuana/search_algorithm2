import streamlit as st
import heapq

st.title("Pertemuan 4 - Informed Search")

menu = st.sidebar.selectbox(
    "Pilih Materi",
    [
        "Greedy Search",
        "A* Search",
        "Admissible Heuristic",
        "Consistent Heuristic"
    ]
)

graph = {
    'A': [('B',1), ('C',4)],
    'B': [('D',2), ('E',5)],
    'C': [('F',1)],
    'D': [],
    'E': [],
    'F': []
}

heuristic = {
    'A': 4,
    'B': 3,
    'C': 2,
    'D': 1,
    'E': 1,
    'F': 0
}

if menu == "Greedy Search":

    st.header("Greedy Best First Search")

    start = st.selectbox(
        "Start Node",
        list(graph.keys())
    )

    goal = st.selectbox(
        "Goal Node",
        list(graph.keys()),
        index=5
    )

    if st.button("Run Greedy"):

        pq = [(heuristic[start], start)]

        visited = set()
        hasil = []

        while pq:

            h, node = heapq.heappop(pq)

            if node not in visited:

                hasil.append(node)

                if node == goal:
                    break

                visited.add(node)

                for neighbor, cost in graph[node]:

                    heapq.heappush(
                        pq,
                        (
                            heuristic[neighbor],
                            neighbor
                        )
                    )

        st.write(" ➜ ".join(hasil))

elif menu == "A* Search":

    st.header("A* Search")

    start = st.selectbox(
        "Start",
        list(graph.keys())
    )

    goal = st.selectbox(
        "Goal",
        list(graph.keys()),
        index=5
    )

    if st.button("Run A*"):

        pq = [(0, start)]

        visited = set()

        hasil = []

        while pq:

            f, node = heapq.heappop(pq)

            if node not in visited:

                hasil.append(node)

                if node == goal:
                    break

                visited.add(node)

                for neighbor, cost in graph[node]:

                    nilai_f = (
                        cost +
                        heuristic[neighbor]
                    )

                    heapq.heappush(
                        pq,
                        (
                            nilai_f,
                            neighbor
                        )
                    )

        st.write(" ➜ ".join(hasil))

elif menu == "Admissible Heuristic":

    actual = st.number_input(
        "Actual Cost",
        value=10
    )

    h = st.number_input(
        "Heuristic",
        value=7
    )

    if st.button("Check"):

        if h <= actual:
            st.success("Admissible")
        else:
            st.error("Tidak Admissible")

elif menu == "Consistent Heuristic":

    hA = st.number_input(
        "h(A)",
        value=5
    )

    hB = st.number_input(
        "h(B)",
        value=3
    )

    cost = st.number_input(
        "Cost",
        value=2
    )

    if st.button("Check Consistency"):

        if hA <= cost + hB:
            st.success("Consistent")
        else:
            st.error("Tidak Consistent")
