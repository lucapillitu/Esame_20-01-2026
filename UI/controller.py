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

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato : {len(self._model._graph)} nodi (artisti)"
                                             f" e : {self._model._graph.number_of_edges()} archi"))



        self._view.btnArtistsConnected.disabled = False
        self._view.btnArtistsConnected.disabled = False
        self._view.ddArtist.disabled = False
        self.popoladd()

        self._view.update_page()

    def popoladd(self):
        self._view.ddArtist.options.clear()
        for a in self._model._graph:
            self._view.ddArtist.options.append(ft.dropdown.Option(key=a.id,text=a.name))


    def handle_connected_artists(self, e):
        id = int(self._view.ddArtist.value)
        a = self._model.get_single_artist(id)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Artisti direttamente collegati all'artista : {a.name}, codice : {a.id}"))

        vicini = []
        for vicino in self._model._graph.neighbors(a):
            peso = self._model._graph[a][vicino]["weight"]
            vicini.append([vicino, peso])

        vicini.sort(key=lambda x: x[0].id)

        for v in vicini:
            self._view.txt_result.controls.append(
                ft.Text(f"[{v[0].id}]: {v[0].name} - numero di generi in comune : {v[1]}"))

        self._view.txtMaxArtists.disabled = False
        self._view.txtMinDuration.disabled = False
        self._view.btnSearchArtists.disabled = False
        self._view.update_page()


    def search_artist(self,e):

        try:
            d_min = float(self._view.txtMinDuration.value)
            if d_min <=0:
                self._view.show_alert(f"inserire un numero valido, maggiore di zero")
                return

        except ValueError as e:
            self._view.show_alert(f"inserire un numero valido : {e}")


        try:
            n_art = int(self._view.txtMaxArtists.value)
            if n_art <=0 or n_art > len(self._view.ddArtist.options):
                self._view.show_alert(f"inserire un numero valido, maggiore di zero e o inferiore al numero totale di artisti possibili")
                return

        except ValueError as f:
            self._view.show_alert(f"inserire un numero valido : {f}")
        self._view.txt_result.controls.clear()

        nodi,peso = self._model.build_path(d_min,n_art,self._view.ddArtist.value)

        self._view.txt_result.controls.append(
            ft.Text(f"Lunghezza {len(nodi)} "))

        for v in nodi:
            self._view.txt_result.controls.append(
                ft.Text(f"[{v.id}]: {v.name} "))

        self._view.txt_result.controls.append(
            ft.Text(f"Peso {peso} "))



        self._view.update_page()










