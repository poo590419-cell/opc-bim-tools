// OPC - Chemin critique (CPM) en Java
// Compiler : javac OpcCpm.java && java OpcCpm
// Meme logique que opc_cpm.py : Java sert quand l'outil devient une application
// robuste (gros plannings, IFC/BCF, interface bureau, integration entreprise).
import java.util.*;

public class OpcCpm {
    record Tache(String id, String nom, int duree, List<String> pred) {}

    public static void main(String[] args) {
        List<Tache> taches = List.of(
            new Tache("A", "Installation chantier", 3, List.of()),
            new Tache("B", "Terrassement", 5, List.of("A")),
            new Tache("C", "Fondations", 7, List.of("B")),
            new Tache("D", "Structure R+1", 20, List.of("C")),
            new Tache("E", "Maconnerie", 15, List.of("D")),
            new Tache("F", "Reseaux / MEP brut", 10, List.of("D")),
            new Tache("G", "Second oeuvre", 18, List.of("E", "F")),
            new Tache("H", "OPR / Reception", 4, List.of("G"))
        );
        Map<String, Tache> parId = new HashMap<>();
        Map<String, List<String>> succ = new HashMap<>();
        for (Tache t : taches) { parId.put(t.id(), t); succ.put(t.id(), new ArrayList<>()); }
        for (Tache t : taches) for (String p : t.pred()) succ.get(p).add(t.id());

        // Ordre topologique (Kahn)
        Map<String, Integer> deg = new HashMap<>();
        for (Tache t : taches) deg.put(t.id(), t.pred().size());
        Deque<String> q = new ArrayDeque<>();
        deg.forEach((k, v) -> { if (v == 0) q.add(k); });
        List<String> ordre = new ArrayList<>();
        while (!q.isEmpty()) {
            String n = q.poll(); ordre.add(n);
            for (String s : succ.get(n)) if (deg.merge(s, -1, Integer::sum) == 0) q.add(s);
        }
        Map<String, Integer> ES = new HashMap<>(), EF = new HashMap<>(), LS = new HashMap<>(), LF = new HashMap<>();
        for (String i : ordre) {
            int es = parId.get(i).pred().stream().mapToInt(EF::get).max().orElse(0);
            ES.put(i, es); EF.put(i, es + parId.get(i).duree());
        }
        int total = EF.values().stream().mapToInt(Integer::intValue).max().orElse(0);
        for (int k = ordre.size() - 1; k >= 0; k--) {
            String i = ordre.get(k);
            int lf = succ.get(i).stream().mapToInt(LS::get).min().orElse(total);
            LF.put(i, lf); LS.put(i, lf - parId.get(i).duree());
        }
        System.out.printf("%-4s %-26s %4s %4s %4s %4s %4s %6s%n", "ID", "Tache", "Dur", "ES", "EF", "LS", "LF", "Marge");
        List<String> critique = new ArrayList<>();
        for (String i : ordre) {
            int marge = LS.get(i) - ES.get(i);
            if (marge == 0) critique.add(i);
            System.out.printf("%-4s %-26s %4d %4d %4d %4d %4d %6d %s%n", i, parId.get(i).nom(),
                parId.get(i).duree(), ES.get(i), EF.get(i), LS.get(i), LF.get(i), marge, marge == 0 ? "CRITIQUE" : "");
        }
        System.out.println("\nDuree totale : " + total + " jours");
        System.out.println("Chemin critique : " + String.join(" -> ", critique));
    }
}
