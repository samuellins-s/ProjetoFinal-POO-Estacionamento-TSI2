class EstacionamentoError(Exception):
    pass


class EstacionamentoLotadoError(EstacionamentoError):
    pass


class VeiculoEstacionadoError(EstacionamentoError):
    pass


class VeiculoNaoEncontradoError(EstacionamentoError):
    pass


class PlacaInvalidaError(EstacionamentoError):
    pass
