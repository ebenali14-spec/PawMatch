package service;

public interface ICompatibilite {
    public ResultatCompatibilite verifierCompatibilite(
        String typeLogement, boolean aJardin, boolean aEnfants,
        boolean aAutresAnimaux, String niveauActivite,
        String espece, String taille, String niveauEnergie,
        boolean compatibleEnfants, boolean compatibleAutresAnimaux,
        boolean besoinJardin);
}