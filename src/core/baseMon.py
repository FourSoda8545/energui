#
#
#
"""
        |> Monitores.
            |>
            |>
"""
#
#
#
"""
Clase base para los módulos de monitoreo.

Define el flujo común de actualización para todos los monitores.
"""


class BaseMon:

    def read(self):
        """
        Obtiene la información del sistema.

        Debe implementarse en la clase hija.
        """

        raise NotImplementedError

    def apply(self, sysInfo, data):
        """
        Actualiza SysInfo.

        Debe implementarse en la clase hija.
        """

        raise NotImplementedError

    def update(self, sysInfo):
        """
        Ejecuta el ciclo completo de actualización.
        """

        data = self.read()

        self.apply(
            sysInfo,
            data
        )