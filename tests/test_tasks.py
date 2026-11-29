def test_health_check(client):
    response = client.get('/api/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'ok'
    assert data['service'] == 'taskflow-backend'


def test_list_tasks_empty(client):
    response = client.get('/api/tasks')
    assert response.status_code == 200
    assert response.get_json() == []


def test_create_and_list_task(client):
    payload = {
        'title': 'Write DEVAA stories',
        'description': 'Prepare TF-101 to TF-106 in Jira'
    }
    create_resp = client.post('/api/tasks', json=payload)
    assert create_resp.status_code == 201
    created = create_resp.get_json()
    assert created['title'] == 'Write DEVAA stories'
    assert created['description'] == 'Prepare TF-101 to TF-106 in Jira'
    assert created['status'] == 'PENDING'
    assert 'id' in created

    list_resp = client.get('/api/tasks')
    assert list_resp.status_code == 200
    tasks = list_resp.get_json()
    assert len(tasks) == 1
    assert tasks[0]['title'] == 'Write DEVAA stories'
