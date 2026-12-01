package service;

public class ResultatCompatibilite {
    private int score;
    private String decision;
    private String message;

    public ResultatCompatibilite() {}

    public int getScore() { return score; }
    public void setScore(int score) { this.score = score; }
    public String getDecision() { return decision; }
    public void setDecision(String decision) { this.decision = decision; }
    public String getMessage() { return message; }
    public void setMessage(String message) { this.message = message; }
}