class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> map = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            // get the target value we want 
            int toMatch = target - nums[i];

            // if hash got the toMatch return
            // exp: toMatch=7, toMatch=2, ..
            if (map.containsKey(toMatch)) {
                // get the key 1 index and current one
                return new int[] { map.get(toMatch), i };
            }

            // else add to hash
            // {2:0}
            map.put(nums[i], i);
        }
        return new int[] {};
    }
}
