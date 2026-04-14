from pydantic import BaseModel, Field

class CosmologyParams(BaseModel):
    H0: float = Field(default=67.4, description="Constante de Hubble no redshift z=0 (km/s/Mpc)", gt=0, lt=200)
    Om0: float = Field(default=0.315, description="Parâmetro de densidade da matéria atual", ge=0, le=1)
    Ode0: float = Field(default=0.685, description="Parâmetro de densidade da energia escura atual", ge=0, le=1)
    z: float = Field(description="Redshift", ge=0, lt=100)

class CosmologyResponse(BaseModel):
    luminosity_distance_mpc: float
    age_gyr: float
    comoving_volume_gpc3: float
