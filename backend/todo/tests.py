from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Task


class TaskWorkflowTests(APITestCase):
    def test_task_can_be_completed_and_reopened(self):
        response = self.client.post(reverse("task-list"), {"title": "Plan the week"})
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        task = Task.objects.get(pk=response.data["id"])
        self.assertFalse(task.completed)
        url = reverse("task-toggle-complete", args=[task.pk])
        for expected in (True, False):
            result = self.client.patch(url)
            self.assertEqual(result.status_code, status.HTTP_200_OK)
            self.assertEqual(result.data["completed"], expected)
            task.refresh_from_db()
            self.assertEqual(task.completed, expected)

    def test_invalid_priority_does_not_create_task(self):
        response = self.client.post(
            reverse("task-list"), {"title": "Call the team", "priority": "Unknown"}
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("priority", response.data)
        self.assertFalse(Task.objects.exists())
