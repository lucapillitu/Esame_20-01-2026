import networkx as nx

from database import dao
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self._connections = []



    def load_artists_with_min_albums(self, min_albums):
        self.artists_list = DAO.get_artists(min_albums)
        self._connections = DAO.get_genre()

        for artist in self.artists_list:
            self._graph.add_node(artist)
            if artist.id in self._connections[0]:
                a2 = null




    def build_graph(self):
        pass

