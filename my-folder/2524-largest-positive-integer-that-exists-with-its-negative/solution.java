class Solution {
    public int findMaxK(int[] nums) {
        // hashset (key with no values)
        Set <Integer> seen = new HashSet<>();

        int max = -1;

        // add everything to hashset
        for (int num: nums) {
            seen.add(num);
        }
        // if not negative try to find its pair
        for (int num: nums) {
            // if that pair actually exists save as max
            if (num > 0 && seen.contains(-num)) {
                max = Math.max(max, num);
            }
        }

        return max;
    }  
}
