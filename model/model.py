import networkx as nx

from database import dao
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = {}
        self._connections = []



    def load_artists_with_min_albums(self, min_albums):
        self.artists_list = DAO.get_artists(min_albums)
        self._connections = DAO.get_genre()

        for artist in self.artists_list.values():
            self._graph.add_node(artist)

        for genre in self.artists_list:
            a1 = self._artists_list[genre[0]]
            a2 = self._artists_list[genre[1]]
            peso = genre[2]#int
            self._graph.add_edge(a1, a2, weight=peso)







    def build_graph(self):
        pass

