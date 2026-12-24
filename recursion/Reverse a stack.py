class Solution:
    def reverseStack(self, stack):

        if not stack:
            return

        temp = stack.pop()

        self.reverseStack(stack)

        self.insertAtBottom(stack, temp)

    def insertAtBottom(self, stack, element):

            if not stack:
                stack.append(element)
                return

            temp = stack.pop()

            self.insertAtBottom(stack, temp)

            stack.append(temp)