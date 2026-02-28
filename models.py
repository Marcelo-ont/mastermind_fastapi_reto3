from typing import Union
from pydantic import BaseModel, Field

class Partido(BaseModel):
    anyo: int
    fase: Union[str, None] = Field(default=None, min_length=1, description="Fase del partido. String mayor que 0")
    equipolocal: Union[str, None] = Field(default=None, min_length=1, description="Equipo local del partido. String mayor que 0")
    goleslocales: Union[int, None] = Field(default=None, gt=0, description="Goles locales del partido. Entero mayor que 0")
    golesvisitante: Union[int, None] = Field(default=None, gt=0, description="Goles visitantes del partido. Entero mayor que 0")
    equipovisitante: Union[str, None] = Field(default=None, min_length=1, description="Equipo visitante del partido. String mayor que 0")
    estaequipoanfitrion: Union[int, None] = Field(default=None, gt=0, description="Equipo anfitrion del partido. Entero mayor que 0")