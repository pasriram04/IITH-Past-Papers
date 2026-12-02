#include <stdio.h>
#include <stdlib.h>

struct Node {
  int data;
  struct Node *next;
};

void print(struct Node *head) {
  struct Node *current = head;
  while (current != NULL) {
    printf("%d ", current->data);
    current = current->next;
  }
  printf("\n");
}

struct Node *create(int data) {
  struct Node *node = (struct Node *)malloc(sizeof(struct Node));
  node->data = data;
  node->next = NULL;
  return node;
}

struct Node *prepend(struct Node *head, struct Node *new) {
  new->next = head;
  return new;
}

struct Node *append(struct Node *head, struct Node *new) {
  if (head == NULL)
    return new;
  struct Node *current = head;
  while (current->next != NULL)
    current = current->next;

  current->next = new;
  return head;
}

struct Node *pop(struct Node *head) {
  if (head == NULL) {
    printf("Empty list, can't pop\n");
    return NULL;
  }
  struct Node *current = head;
  if (current->next == NULL) {
    free(current);
    return NULL;
  }
  while (current->next->next != NULL)
    current = current->next;

  free(current->next);
  current->next = NULL;
  return head;
}

struct Node *chop(struct Node *head) {
  if (head == NULL) {
    printf("Empty list, can't chop\n");
    return NULL;
  }
  if (head->next == NULL) {
    free(head);
    return NULL;
  }
  struct Node *new = head->next;
  free(head);
  return new;
}

int main(void) {
  struct Node *node1 = create(2);
  struct Node *node2 = create(3);
  struct Node *node3 = create(4);
  struct Node *head = append(node1, node2);
  head = prepend(head, node3);
  print(head);
  head = pop(head);
  print(head);
  head = chop(head);
  print(head);
  head = chop(head);
  print(head);
  head = pop(head);
  head = chop(head);
}
