import java.io.*;
import java.lang.reflect.Field;
import java.util.BitSet;

public class DumpSuffixTable {
    public static void main(String[] args) throws Exception {
        Class<?> engine = PositiveGrowthP60EndpointSearch.class;
        Field suffixField = engine.getDeclaredField("KINEMATIC_REACHABLE");
        Field stateField = engine.getDeclaredField("P60_STATE_REACHABLE");
        suffixField.setAccessible(true);
        stateField.setAccessible(true);
        long[][][] suffixes = (long[][][]) suffixField.get(null);
        BitSet[][] reachable = (BitSet[][]) stateField.get(null);
        try (DataOutputStream out = new DataOutputStream(new BufferedOutputStream(new FileOutputStream(args[0])))) {
            for (int r = 0; r <= 60; r++) {
                for (int q = 0; q < 4; q++) {
                    out.writeInt(suffixes[r][q].length);
                    for (long key : suffixes[r][q]) out.writeInt((int)key);
                    out.writeInt(reachable[r][q].cardinality());
                    for (int i = reachable[r][q].nextSetBit(0); i >= 0; i = reachable[r][q].nextSetBit(i+1)) out.writeInt(i);
                }
            }
        }
    }
}
