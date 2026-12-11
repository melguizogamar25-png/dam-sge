def maraton_series(horas):
    dias = horas // 24
    horas_restantes = horas % 24
    return (dias, horas_restantes)
