class Solution {
    public boolean isAnagram(String s, String t) {
        Map<Character, Integer> letterCountS = new HashMap<>();
        Map<Character, Integer> letterCountT = new HashMap<>();

        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (letterCountS.containsKey(c)) {
                letterCountS.put(c, letterCountS.get(c) + 1);
                continue;
            }

            letterCountS.put(c, 1);
        }

        for (int i = 0; i < t.length(); i++) {
            char c = t.charAt(i);
            if (letterCountT.containsKey(c)) {
                letterCountT.put(c, letterCountT.get(c) + 1);
                continue;
            }

            letterCountT.put(c, 1);
        }

        return letterCountT.equals(letterCountS);
    }
}
