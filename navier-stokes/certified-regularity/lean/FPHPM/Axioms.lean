import FPHPM.EnstrophyBarrier
import FPHPM.CriticalGalerkin
import FPHPM.Torus
import FPHPM.APosteriori
import FPHPM.CertificateRecursion
import FPHPM.Certificates
import FPHPM.Controls
import FPHPM.NonVacuity

open FPHPM.NavierStokes

#print axioms enstrophy_bounded_of_small
#print axioms scalar_pair_sharp
#print axioms leray_rate
#print axioms norm_lerayProj_le
#print axioms norm_galerkinForce_le
#print axioms galerkin_critical_norm_le
#print axioms torus_galerkin_critical_norm_le
#print axioms perturbation_le_majorant
#print axioms galerkin_aposteriori
#print axioms foldl_bound
#print axioms le_stepE
#print axioms TaylorGreen_3_32.closes
#print axioms KidaMurakami_1_4.closes
#print axioms TaylorGreen_5_64.closes
#print axioms KidaMurakami_3_16.closes
#print axioms single_mode_isGalerkinSolution
#print axioms critical_hypotheses_nonvacuous
#print axioms Controls.drift_isSmoothSolution
#print axioms Controls.nonunique_with_unrestricted_pressure
#print axioms Controls.shear_isSmoothSolution
#print axioms Controls.shear_periodic
#print axioms Controls.shear_ne_zero
