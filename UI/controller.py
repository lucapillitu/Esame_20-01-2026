import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        try :
            n_alb = int(self._view.txtNumAlbumMin.value)
            if n_alb < 1 :
                self._view.show_alert(f"inserire un numero valido, maggiore di zero")
                return

        except ValueError as e:
            self._view.show_alert(f"inserire un numero valido : {e}")
        self._model.load_artists_with_min_albums(n_alb)

        self._view.txt_result.clear()
        self._view.txt_result.append(ft.Text(f"Grafo creato : {len(self._model._graph)} nodi (artisti)"
                                             f"e{self._model._graph.number_of_edges()} archi"))



        self._view.btnArtistsConnected.disabled = False
        self._view.btnArtistsConnected.disabled = False

        self._view.page.update()



    def handle_connected_artists(self, e):
        pass


