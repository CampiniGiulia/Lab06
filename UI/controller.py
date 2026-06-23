import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self._retailer = None
        self._anno= None
        self._brand = None


    def read_anno(self, e):
        if e.control.value == "None":
            self._anno = None
        else:
            self._anno = int(e.control.value)
        print(self._anno)


    def populate_dd_brand(self):
        brand = self._model.getAllBrand()
        for b in brand:
            self._view.dd_brand.options.append(ft.dropdown.Option(b))
        self._view.update_page()

    def read_retailer(self, e):
        if e.control.value == "None":
            self._retailer = None
        else:
            self._retailer = e.control.value
        print(self._retailer)

    def populate_dd_retailer(self):
        retailer = self._model.getAllRetailers()
        for r in retailer:
            self._view.dd_retailer.options.append(ft.dropdown.Option(r))
        self._view.update_page()

    def handle_top_vendite(self, e):
        topVendite = self._model.getTopVendite(self._anno, self._brand, self._retailer)
        self._view.lst_result.controls.clear()
        for v in topVendite:
            self._view.lst_result.controls.append(ft.Text(f"{v}"))
        self._view.update_page()

    def read_brand(self, e):
        if e.control.value == "None":
            self._brand= None
        else:
            self._brand = e.control.value
        print(self._brand)

    def populate_dd_anno(self):
        anni = self._model.getAllYears()
        for a in anni:
            self._view.dd_anno.options.append(ft.dropdown.Option(a))
        self._view.update_page()


    def handle_analizza_vendite(self, e):
        campi = self._model.getAnalizzaVendite(self._anno, self._brand, self._retailer)
        self._view.lst_result.controls.clear()
        self._view.lst_result.controls.append(ft.Text(f"Statisitche vendite: "))
        self._view.lst_result.controls.append(ft.Text(f"Giro d'affari: {campi[0]}"))
        self._view.lst_result.controls.append(ft.Text(f"numero vendite: {campi[3]}"))
        self._view.lst_result.controls.append(ft.Text(f"Numero Retailer: {campi[1]}"))
        self._view.lst_result.controls.append(ft.Text(f"Numero Prod: {campi[2]}"))
        self._view.update_page()

