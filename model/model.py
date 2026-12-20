import networkx as nx

from database import dao
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists = {}
        self._connections = []

    def load_artists_with_min_albums(self, min_albums):
        if self._graph is not None:
            self._graph = nx.Graph()
        self._artists = DAO.get_artists(min_albums)
        self._connections = DAO.get_genre()

        for artist in self._artists.values():
            self._graph.add_node(artist)

        for genre in self._connections:
            if genre[0] in self._artists and genre[1] in self._artists:
                a1 = self._artists[genre[0]]
                a2 = self._artists[genre[1]]
                self._graph.add_edge(a1, a2, weight=int(genre[2]))


    def get_single_artist(self,id):
        return self._artists[id]




    def build_path(self,n_min,art,nodo):
        a = self.get_single_artist(int(nodo))#artista nodo principale

        n_ms = n_min * 60 * 1000
        self._validi = DAO.get_artisti_validi(n_ms)

        self._best_path = []
        self._best_peso = -1

        # la partenza stessa deve essere valida
        if a.id not in self._validi:
            return [], 0

        self._ricorsione([a], 0, art)
        return self._best_path, self._best_peso

    def _ricorsione(self, parziale, peso, n_art):
        # CASO BASE: raggiunta la lunghezza richiesta
        if len(parziale) == n_art:
            if peso > self._best_peso:
                self._best_peso = peso
                self._best_path = list(parziale)
            return

        corrente = parziale[-1]
        for vicino in self._graph.neighbors(corrente):
            if vicino not in parziale and vicino.id in self._validi:
                peso_arco = self._graph[corrente][vicino]["weight"]
                parziale.append(vicino)
                self._ricorsione(parziale, peso + peso_arco, n_art)
                parziale.pop()









