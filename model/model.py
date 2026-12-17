import networkx as nx

from database import dao
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []


    def load_artists_with_min_albums(self, min_albums):
        self.artists_list = DAO.get_artists(min_albums)
        for artist in self.artists_list:
            self._graph.add_node(artist)



    def build_graph(self):
        pass

