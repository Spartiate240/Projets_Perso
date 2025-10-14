/** Author : Durollet Pierre
 */

import java.io.BufferedReader;
import java.io.FileReader;
import java.io.IOException;

public class Dijkstra {


    /* Input: Graph.txt     start_node
     * Output: List of the distances from start_node to all other nodes.
     * main: good. Recheck algo
     */
    public static void main(String[] args) {
        String filePath = args[0] + ".txt";
       try (BufferedReader br = new BufferedReader(new FileReader(filePath))) {
            String line;
            int origin = Integer.parseInt(args[1]);
            // Set nb of nodes from 1st line
            line = br.readLine();
            int nb_nodes = Integer.parseInt(line);
            int[][] graph = new int[nb_nodes][nb_nodes];

            // Initializing graph:
            // Change file to int[][]  -- set graph values
            while ((line = br.readLine())!= null) {

                for (int i = 0; i < nb_nodes; i++) {
                    // Is supposed to print the graph
                    //System.out.println(line);
                    String[] values = line.split(" ");
                    for (int j = 0; j < nb_nodes; j++) {
                        graph[i][j] = Integer.parseInt(values[j]);
                    }
                    line = br.readLine();
                }
            }

            Dijkstra.dijkstra(graph, origin, nb_nodes);
        } catch (IOException e) {
                System.out.println("File does not have the correct format:");
                System.out.println("The graph needs to be a square matrix.");
            }
    }


    //TODO Redo all:
    public static void dijkstra(int[][] graph, int src, int nb_nodes) {
        int n = nb_nodes;
        int[] dist = new int[n];
        boolean[] visited = new boolean[n];
        for (int i = 0; i < n; i++) {
            dist[i] = Integer.MAX_VALUE;
            visited[i] = false;
        }
        dist[src] = 0;
        for (int i = 0; i < n - 1; i++) {
            int u = minDistance(dist, visited);
            visited[u] = true;
            for (int v = 0; v < n; v++) {
                if (!visited[v] && graph[u][v] != 0 && dist[u] != Integer.MAX_VALUE && dist[u] + graph[u][v] < dist[v]) {
                    dist[v] = dist[u] + graph[u][v];
                }
            }
        }
        System.out.println("Minimum distance from source " + src + " to all other vertices:" + dist);
    }

    public static int minDistance(int[] dist, boolean[] visited) {
        int min = Integer.MAX_VALUE;
        int min_index = -1;
        for (int i = 0; i < dist.length; i++) {
            if (!visited[i] && dist[i] <= min) {
                min = dist[i];
                min_index = i;
            }
        }
        return min_index;
    }
}