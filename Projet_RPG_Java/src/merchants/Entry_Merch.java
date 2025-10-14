package merchants;
import mobs.Entity;
import mobs.Inventory;
import items.*;


public class Entry_Merch extends Merchant {


    public Entry_Merch() {
        super("Anthony" ,1000000000, 1000000000, 1000000000, 0, 1000000000, generate_goods());
    }

    private static Inventory generate_goods() {
        Inventory goods = new Inventory();
        
        return goods;
    }

}
