import mph

client = mph.start()
model = client.load('moraine dam.mph')
pymodel = model.java
Studies = model.studies()
# Global Parameter
pymodel.param().set("lambda_s", "5[W/(m*K)]")
pymodel.param().set("Cw", "4182[J/(kg*K)]")
pymodel.param().set("Ci", "2060[J/(kg*K)]")
pymodel.param().set("Cs", "1711.5[J/(kg*K)]")
pymodel.param().set("rho_w", "1000[kg/m^3]")
pymodel.param().set("rho_i", "920[kg/m^3]")
pymodel.param().set("rho_s", "2459[kg/m^3]")
pymodel.param().set("L", "334[kJ/kg]")  # latent heat of phase change
pymodel.param().set("epsilon_p", "0.37")
pymodel.param().set("beta", "1e-8[1/Pa]")
pymodel.param().set("Sw_ri", "0.01")
pymodel.param().set("Sw_res", "0.1")
pymodel.param().set("mu_w", "1.793e-3[Pa*s]")
pymodel.param().set("k_int", "1.3e-10[m^2]")
pymodel.param().set("Omega0", "30")  # backwater coefficient
pymodel.param().set("T_pc", "-0.5[degC]")
pymodel.param().set("delta_H_dLx", "3[%]")
pymodel.param().set("W", "0.5[K]")  # Phase transition interval
pymodel.param().set("epsilon_I", "0.8")
pymodel.param().set("kp", "3")
pymodel.param().set("rho_psi", "rho_i*epsilon_p+(1-epsilon_p)*rho_s")
pymodel.param().set("rho_psw", "rho_w*epsilon_p+(1-epsilon_p)*rho_s")
pymodel.param().set("rho_si", "rho_i*epsilon_I+(1-epsilon_I)*rho_s")
pymodel.param().set("rho_sw", "rho_w*epsilon_I+(1-epsilon_I)*rho_s")
pymodel.param("par2").set("E_soil", "800[MPa]")
pymodel.param("par2").set("nu_soil", "0.35")
pymodel.param("par2").set("rho_wat", "1000[kg/m^3]")
pymodel.param("par2").set("psi", "0.3[1]")
pymodel.param("par2").set("c", "0.5[MPa]")  # ICohesive force of moraine skeleton
pymodel.param("par2").set("c_u1", "0.15[MPa]")  # Cohesive force after melting of moraine skeleton
pymodel.param("par2").set("phi_sat", "14[deg]")
pymodel.param("par2").set("phi_un", "8[deg]")
pymodel.param("par2").set("FOS", "1")
pymodel.param("par2").set("nu_ice", "0.35")
pymodel.param("par2").set("c_i", "1[MPa]")
pymodel.param("par2").set("c_u2", "0.1[MPa]")
pymodel.param("par2").set("c_r", "5[MPa]")
pymodel.param("par2").set("c_u3", "1.5[MPa]")
pymodel.param("par2").set("phi_sati", "40[deg]")
pymodel.param("par2").set("phi_uni", "20[deg]")
pymodel.param("par2").set("E_soil_T", "100[MPa]")
pymodel.param("par2").set("E_soil_w", "80[MPa]")
pymodel.param("par2").set("E_soil_T_i", "800[MPa]")


pymodel.component("comp1").func("an1").set("funcname", "f_phtr")  # Ice-water phase transition function
pymodel.component("comp1").func("an1").set("expr", "exp(-((T-273.15)/W)^2)*(T<273.15)+1*(T>=273.15)")
pymodel.component("comp1").func("an1").set("args", "T")
pymodel.component("comp1").func("an1").setIndex("argunit", "K", 0)
pymodel.component("comp1").func("an1").setIndex("plotargs", 270, 0, 1)
pymodel.component("comp1").func("an1").setIndex("plotargs", 275, 0, 2)

pymodel.component("comp1").variable().create("var1")
pymodel.component("comp1").variable("var1").set("Omega", "Omega0+20*(1-f_phtr(T))")
pymodel.component("comp1").variable("var1").set("kr_I", "max(10^(-Omega*epsilon_I*(1-Sw)),1e-10)")
pymodel.component("comp1").variable("var1").set("kappa_I", "k_int*kr_I")
pymodel.component("comp1").variable("var1").set("Sw", "Sw_res+(1-Sw_res)*f_phtr(T)")
pymodel.component("comp1").variable("var1").set("Sw_I", "Sw_ri+(1-Sw_ri)*f_phtr(T)")
pymodel.component("comp1").variable("var1").set("Saturated", "dl.Hp>=0")
pymodel.component("comp1").variable("var1").set("Unsaturated", "dl.Hp<0")
pymodel.component("comp1").variable("var1").set("C", "(c*ht.theta1 + C_u1*ht.theta2)/FOS")  # Cohesive force of moraine layer
pymodel.component("comp1").variable("var1").set("PHI", "atan(tan(phi_un)/FOS)*Unsaturated+atan(tan(phi_sat)/FOS)*Saturated")
pymodel.component("comp1").variable("var1").set("C_i", "(c_i*ht.theta1 + C_u2*ht.theta2)/FOS")  # Buried ice cohesion
pymodel.component("comp1").variable("var1").set("PHI_i", "atan(tan(phi_uni)/FOS)*Unsaturated+atan(tan(phi_sati)/FOS)*Saturated")
pymodel.component("comp1").variable("var1").set("C_r", "(c_r*ht.theta1 + C_u3*ht.theta2)/FOS")  # Rock layer cohesion
pymodel.component("comp1").variable("var1").set("PHI_r", "atan(tan(phi_r)/FOS)")


geom = pymodel.geom().create("geom1", 2)
geo_file = r"C:\path\Simplified geometry.mphbin"  # Import geometry file
import_node = geom.create("imp1", "Import")
import_node.set("source", "file")
import_node.set("filename", geo_file)
import_node.run()
geom.run()

pymodel.component().create("comp1")
pymodel.component("comp1").material("water liquid")  # Liquid water material
pymodel.component("comp1").material("water solid")  # Ice material
pymodel.component("comp1").material("soild")  # Moraine skeleton material
pymodel.component("comp1").material("granite")  # rock material
pymodel.component("comp1").material("frozen")  # Moraine porous material
pymodel.component("comp1").material("buried ice")  # Buried Ice Porous Materials
pymodel.component("comp1").material("rock")  # Rock porous materials


pymodel.component("comp1").physics("dl").selection().set(2, 3, 5, 7, 9, 11, 13, 15, 16, 18)  # darcy law
pymodel.component("comp1").physics("dl").selection().all()
pymodel.component("comp1").physics("dl").prop("PhysicalModelProperty").set("dz", "10[m]")
pymodel.component("comp1").physics("dl").prop("PhysicalModelProperty").set("pref", "0.57[atm]")
pymodel.component("comp1").physics("ht").feature("porous1").feature("fluid1").set("u_src", "root.comp1.dl.u")
pymodel.component("comp1").physics("dl").prop("GravityEffects").set("IncludeGravity", True)
pymodel.component("comp1").physics("dl").feature("porous1").set("storageModelType", "userdef")
pymodel.component("comp1").physics("dl").feature("porous1").set("Sp", "Sw*epsilon_p*beta")
pymodel.component("comp1").physics("dl").create("gr1", "Gravity", -1)
pymodel.component("comp1").physics("dl").feature("ms1").selection().set(1, 2)
pymodel.component("comp1").physics("dl").feature("ms1").set("Qm", "dl.epsilon*(rho_i-rho_w)*d(Sw,TIME)")
pymodel.component("comp1").physics("dl").feature("ms1").selection().set(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18)
pymodel.component("comp1").physics("dl").feature("ph1").selection().set(12, 13, 14, 15, 16, 17, 19, 21, 23)
pymodel.component("comp1").physics("dl").feature("ph1").set("Hp0", "-y")
pymodel.component("comp1").physics("dl").feature("ph2").selection().set(1)
pymodel.component("comp1").physics("dl").feature("ph2").set("Hp0", "-y-52")
pymodel.component("comp1").physics("dl").feature("porous2").selection().set(1, 4, 6, 8, 10, 12, 14, 17)
pymodel.component("comp1").physics("dl").feature("porous2").set("Sp", "Sw_I*epsilon_I*beta")
pymodel.component("comp1").physics("dl").feature("ph3").selection().set(3);

pymodel.component("comp1").physics("ht").selection().set(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18)  # Porous heat transfer
pymodel.component("comp1").physics("ht").prop("ShapeProperty").set("order_temperature", 1)
pymodel.component("comp1").physics("ht").prop("PhysicalModelProperty").set("IsothermalDomain", False)
pymodel.component("comp1").physics("ht").prop("PhysicalModelProperty").set("dz", "10[m]")

pymodel.component("comp1").physics("ht").feature("porous1").feature("fluid1").feature("phc1").set("MaterialPhase1", "water solid")
pymodel.component("comp1").physics("ht").feature("porous1").feature("fluid1").feature("phc1").set("MaterialPhase2", "water liquid")
pymodel.component("comp1").physics("ht").feature("porous1").feature("fluid1").feature("phc1").set("PhaseTransitionFunction12", "userdef")
pymodel.component("comp1").physics("ht").feature("porous1").feature("fluid1").feature("phc1").set("L_pc12", "334[kJ/kg]")
pymodel.component("comp1").physics("ht").feature("porous1").feature("fluid1").feature("phc1").set("alpha12", "f_phtr(T)")
pymodel.component("comp1").physics("ht").feature("porous1").feature("pm1").set("porousMatrixPropertiesType", "solidPhaseProperties")
pymodel.component("comp1").physics("ht").feature("porous1").feature("pm1").set("minput_strainreferencetemperature_src", "fromCommonDef")
pymodel.component("comp1").physics("ht").feature("porous1").feature("imf1").set("minput_strainreferencetemperature_src", "userdef")
pymodel.component("comp1").physics("ht").feature("porous1").feature("imf1").set("minput_strainreferencetemperature", "274.15[K]")
pymodel.component("comp1").physics("ht").feature("init2").selection().set(2)
pymodel.component("comp1").physics("ht").feature("init2").set("Tinit", "0[degC]")
pymodel.component("comp1").physics("ht").feature("init2").selection().set(2, 4)
pymodel.component("comp1").physics("ht").feature("init3").selection().set(1, 3)
pymodel.component("comp1").physics("ht").feature("hf1").selection().set(7, 10)
pymodel.component("comp1").physics("ht").feature("hf1").setIndex("materialType", "solid", 0)
pymodel.component("comp1").physics("ht").feature("hf1").set("HeatFluxType", "ConvectiveHeatFlux")
pymodel.component("comp1").physics("ht").feature("hf1").set("Text", "air(t)")
pymodel.component("comp1").physics("ht").feature("hf1").selection().set(10, 11, 16)
pymodel.component("comp1").physics("ht").feature("hf1").set("h", "hc(t)")
pymodel.component("comp1").physics("ht").feature("hf1").set("HeatTransferCoefficientType", "UserDef")
pymodel.component("comp1").physics("ht").feature("hf1").selection().set(5, 6)
pymodel.component("comp1").physics("ht").feature("temp1").selection().set(2, 5, 12, 30)
pymodel.component("comp1").physics("ht").feature("temp1").set("T0", "-1.66[degC]")
pymodel.component("comp1").physics("ht").feature("temp1").selection().set(2, 8)
pymodel.component("comp1").physics("ht").feature("ifl0").selection().set(12, 18)
pymodel.component("comp1").physics("ht").feature("ifl0").set("Tustr", "water0(t)")
pymodel.component("comp1").physics("ht").feature("ifl1").selection().set(13, 20)
pymodel.component("comp1").physics("ht").feature("ifl1").set("Tustr", "water1(t)")
pymodel.component("comp1").physics("ht").feature("ifl2").selection().set(14, 22)
pymodel.component("comp1").physics("ht").feature("ifl2").set("Tustr", "water2(t)")
pymodel.component("comp1").physics("ht").feature("ifl3").selection().set(15)
pymodel.component("comp1").physics("ht").feature("ifl3").set("Tustr", "water3(t)")
pymodel.component("comp1").physics("ht").feature("ifl4").selection().set(16)
pymodel.component("comp1").physics("ht").feature("ifl4").set("Tustr", "water4(t)")
pymodel.component("comp1").physics("ht").feature("ifl5").selection().set(17)
pymodel.component("comp1").physics("ht").feature("ifl5").set("Tustr", "water5(t)")
pymodel.component("comp1").physics("ht").feature("ifl6").selection().set(19)
pymodel.component("comp1").physics("ht").feature("ifl6").set("Tustr", "water6(t)")
pymodel.component("comp1").physics("ht").feature("ifl7").selection().set(21)
pymodel.component("comp1").physics("ht").feature("ifl7").set("Tustr", "water7(t)")
pymodel.component("comp1").physics("ht").feature("ifl8").selection().set(23)
pymodel.component("comp1").physics("ht").feature("ifl8").set("Tustr", "water8(t)")
pymodel.component("comp1").physics("ht").feature("ofl1").selection().set(1, 3)

pymodel.component("comp1").physics("rad").selection().set(5, 6)  # heat transfer by radiation
pymodel.component("comp1").physics("rad").prop("RadiationSettings").set("useRadiationGroups", False)
pymodel.component("comp1").physics("rad").prop("RadiationSettings").set("wavelengthDependenceOfSurfaceProperties", "SolarAndAmbient")
pymodel.component("comp1").physics("rad").feature("dsurf1").set("Tamb", "air(t)")
pymodel.component("comp1").physics("rad").feature("dsurf1").set("includeDiffuseIrradiance", False)
pymodel.component("comp1").physics("rad").feature("dsurf1").set("epsilon_radSolAmb_mat", "userdef")
pymodel.component("comp1").physics("rad").feature("dsurf1").set("ambientEmissivitySolAmb", "Blackbody")
pymodel.component("comp1").physics("rad").feature("dsurf1").set("epsilon_radSolAmb", "ep(t)")
pymodel.component("comp1").physics("rad").feature("ers1").set("sourcePosition", "InfiniteDistance")
pymodel.component("comp1").physics("rad").feature("ers1").set("radiationIntensityInfSolAmb", "userdefBand")
pymodel.component("comp1").physics("rad").feature("ers1").setIndex("q0s_bandSolAmb", "solar(t)", 0, 0)
pymodel.component("comp1").physics("rad").feature("ers1").setIndex("q0s_bandSolAmb", "thermal(t)", 1, 0)

pymodel.physics().create("solid", "SolidMechanics", "geom1")  # solid mechanics
pymodel.component("comp1").physics("solid").prop("d").set("d", 10)
pymodel.component("comp1").physics("solid").feature("lemm1").feature("exs1").set("StressInputType", "PorePressure")
pymodel.component("comp1").physics("solid").feature("lemm1").feature("exs1").set("pA", "p*Saturated")
pymodel.component("comp1").physics("solid").feature("lemm1").feature("exs1").set("alphaB_mat", "userdef")
pymodel.component("comp1").physics("solid").feature("lemm1").feature("exs1").set("alphaB", 1)
pymodel.component("comp1").physics("solid").feature("lemm1").feature("exs1").set("pref", "0.57[atm]")
pymodel.component("comp1").physics("solid").feature("lemm1").create("sopl1", "SoilPlasticity", 2)
pymodel.component("comp1").physics("solid").feature("lemm1").feature("sopl1").set("Ff", "Drucker-Prager")
pymodel.component("comp1").physics("solid").feature("lemm1").create("iss1", "InitialStressandStrain", 2)
pymodel.component("comp1").physics("solid").feature("fix1").selection().set(2, 8)
pymodel.component("comp1").physics("solid").feature("bndl1").selection().set(12, 13, 14, 15, 16, 17, 19, 21, 23)
pymodel.component("comp1").physics("solid").feature("bndl1").set("p", "p")
pymodel.component("comp1").physics("solid").create("gacc1", "GravityAcceleration", -1)
pymodel.component("comp1").physics("solid").feature("roll1").selection().set(24, 25)

pymodel.component("comp1").multiphysics("htrad1").set("Rad_physics", "rad")
pymodel.component("comp1").multiphysics("htrad1").selection().all()
pymodel.component("comp1").multiphysics("htrad1").set("Heat_physics", "ht")

pymodel.component("comp1").mesh("mesh1").feature("size").set("custom", False)
pymodel.component("comp1").mesh("mesh1").feature("size").set("hauto", 3)
pymodel.component("comp1").mesh("mesh1").feature("ftri1").set("smoothmaxiter", 20)
pymodel.component("comp1").mesh("mesh1").feature("ftri1").set("smoothmaxdepth", 20)
pymodel.component("comp1").mesh("mesh1").feature("ftri1").feature("dis1").selection().set(11)
pymodel.component("comp1").mesh("mesh1").feature("ftri1").feature("dis1").set("numelem", 70)
pymodel.component("comp1").mesh("mesh1").feature("ftri1").feature("dis2").selection().set(13)
pymodel.component("comp1").mesh("mesh1").feature("ftri1").feature("dis2").set("numelem", 10)
pymodel.component("comp1").mesh("mesh1").feature("ftri1").feature("dis2").selection().set(9, 11)

pymodel.study().create("std2")  # The main settings of the solver
pymodel.study("std2").feature("time").set("geometricNonlinearity", False)
pymodel.study("std2").feature("time").set("useinitsol", False)
pymodel.study("std2").feature("time").set("useadvanceddisable", False)
pymodel.study("std2").feature("time").set("useparam", False)
pymodel.study("std2").feature("time").set("tunit", "Ms")
pymodel.study("std2").feature("time").set("tlist", "range(0,2.6,2457.13)")
pymodel.sol("sol2").feature("t1").feature("fc1").set("dtech", "auto")
pymodel.sol("sol2").feature("t1").feature("fc1").set("minstep", 1.0E-15)
pymodel.sol("sol2").feature("t1").feature("fc1").set("maxiter", 200)

pymodel.study().run()