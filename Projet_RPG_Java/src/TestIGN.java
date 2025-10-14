public class TestIGN {
    public static void main (String[] args) {
        if (args.length != 1) {
            System.out.println("Wrong input number detected. 1 is expected");
            System.out.println("Please compile again.");
            return;
        } else { 
            String name = args[0];
            String path = "/home/pierre/Documents/Privé/Projets_Persos/Projet_RPG_Java/src/PlayerFiles/" + name;
            try {
                Player player = PlayerFile.createPlayer(name);
                PlayerFile.createFile(player,path); // Creates sucessfully, as checked with TestFile.java
            } catch (Exception e) {
                System.err.println("Username does not exist, please try again.");
                return;
            }
        }
        System.out.println("Username found and player created successfully.");

    }
}
