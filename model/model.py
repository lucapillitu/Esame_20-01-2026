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







    def build_graph(self):
        pass

