import networkx as nx

from database import dao
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists = {}
        self._connections = []



    def load_artists_with_min_albums(self, min_albums):
        self.artists = DAO.get_artists(min_albums)
        self._connections = DAO.get_genre()

        for artist in self.artists.values():
            self._graph.add_node(artist)

        for genre in self._connections:
            print(genre)
            a1 = self._artists[genre[0]]
            a2 = self._artists[genre[1]]
            peso = int(genre[2])#int
            self._graph.add_edge(a1, a2, weight=peso)







    def build_graph(self):
        pass

