package service;

import javax.jws.WebParam;
import javax.jws.WebService;

@WebService(targetNamespace="http://service/", portName="CompatibilitePort", serviceName="CompatibiliteService")
public class Compatibilite implements ICompatibilite {

    public ResultatCompatibilite verifierCompatibilite(
        @WebParam(name="typeLogement") String typeLogement,
        @WebParam(name="aJardin") boolean aJardin,
        @WebParam(name="aEnfants") boolean aEnfants,
        @WebParam(name="aAutresAnimaux") boolean aAutresAnimaux,
        @WebParam(name="niveauActivite") String niveauActivite,
        @WebParam(name="espece") String espece,
        @WebParam(name="taille") String taille,
        @WebParam(name="niveauEnergie") String niveauEnergie,
        @WebParam(name="compatibleEnfants") boolean compatibleEnfants,
        @WebParam(name="compatibleAutresAnimaux") boolean compatibleAutresAnimaux,
        @WebParam(name="besoinJardin") boolean besoinJardin) {

        int score = 100;
        boolean elimine = false;
        StringBuilder raisons = new StringBuilder();

       
        if (espece == null || espece.trim().isEmpty()) {
            ResultatCompatibilite err = new ResultatCompatibilite();
            err.setScore(0);
            err.setDecision("ERREUR");
            err.setMessage("Animal introuvable.");
            return err;
        }
        if (besoinJardin && !aJardin) {
            elimine = true;
            raisons.append("L'animal a besoin d'un jardin. ");
        }
        if (aEnfants && !compatibleEnfants) {
            elimine = true;
            raisons.append("L'animal n'est pas compatible avec les enfants. ");
        }

       
        if (aAutresAnimaux && !compatibleAutresAnimaux) {
            score -= 25;
            raisons.append("Pas compatible avec les autres animaux. ");
        }
     
        if ("appartement".equalsIgnoreCase(typeLogement) && "grand".equalsIgnoreCase(taille)) {
            score -= 15;
            raisons.append("Grand animal en appartement. ");
        }

       
        int ecart = Math.abs(niveau(niveauActivite) - niveau(niveauEnergie));
        if (ecart > 0) {
            score -= ecart * 15;
            raisons.append("Niveau d'energie different du niveau d'activite. ");
        }

        if (score < 0) score = 0;

        ResultatCompatibilite r = new ResultatCompatibilite();
        r.setScore(score);
        if (elimine || score < 60) {
            r.setDecision("REFUSE");
        } else {
            r.setDecision("ACCEPTE");
            if (raisons.length() == 0) raisons.append("Profil tres compatible.");
        }
        r.setMessage(raisons.toString().trim());
        return r;
    }

    private int niveau(String s) {
        if (s == null) return 2;
        s = s.toLowerCase();
        if (s.equals("calme") || s.equals("faible")) return 1;
        if (s.equals("actif") || s.equals("eleve")) return 3;
        return 2;
    }
}