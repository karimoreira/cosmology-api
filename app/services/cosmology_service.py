from abc import ABC, abstractmethod
from astropy.cosmology import LambdaCDM, FlatLambdaCDM
import astropy.units as u
from app.models.schemas import CosmologyParams, CosmologyResponse

class ICosmologyModel(ABC):
    @abstractmethod
    def calculate(self, params: CosmologyParams) -> CosmologyResponse:
        pass

class AstropyCosmologyService(ICosmologyModel):
    def calculate(self, params: CosmologyParams) -> CosmologyResponse:
        if abs(params.Om0 + params.Ode0 - 1.0) < 1e-5:
            cosmo = FlatLambdaCDM(H0=params.H0, Om0=params.Om0)
        else:
            cosmo = LambdaCDM(H0=params.H0, Om0=params.Om0, Ode0=params.Ode0)
        
        lum_dist = cosmo.luminosity_distance(params.z).to(u.Mpc).value
        age = cosmo.age(params.z).to(u.Gyr).value
        comoving_vol = cosmo.comoving_volume(params.z).to(u.Gpc**3).value
        
        return CosmologyResponse(
            luminosity_distance_mpc=float(lum_dist),
            age_gyr=float(age),
            comoving_volume_gpc3=float(comoving_vol)
        )
