class EstacionamentoError(Exception):
    pass


class EstacionamentoLotadoError(EstacionamentoError):
    pass


class VeiculoJaEstacionadoError(EstacionamentoError):
    pass


class VeiculoNaoEncontradoError(EstacionamentoError):
    pass


class PlacaInvalidaError(EstacionamentoError):
    pass