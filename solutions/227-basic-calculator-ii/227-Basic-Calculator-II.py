class Solution:
    def calculate(self, s: str) -> int:
        st = []
        num = 0
        sign = '+'

        for i in range(len(s)):
            ch = s[i]

            if ch.isdigit():
                num = num * 10 + int(ch)

            if (not ch.isdigit() and ch != ' ') or i == len(s)-1:

                if sign == '+':
                    st.append(num)

                elif sign == '-':
                    st.append(-num)

                elif sign == '*':
                    st.append(st.pop() * num)

                elif sign == '/':
                    top = st.pop()
                    st.append(int(top / num))

                sign = ch
                num = 0

        return sum(st)