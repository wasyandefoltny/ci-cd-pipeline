# CI/CD Pipeline — запуск лабораторної

## 1. Docker Desktop

Запустіть Docker Desktop у режимі Linux containers. Відкрийте PowerShell у VS Code.

```powershell
git clone https://github.com/wasyandefoltny/ci-cd-pipeline.git
cd ci-cd-pipeline
docker build -t my-jenkins .
docker run -d -p 127.0.0.1:8080:8080 -p 127.0.0.1:50000:50000 -v jenkins_home:/var/jenkins_home --name jenkins my-jenkins
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Відкрийте http://localhost:8080, вставте пароль, завершіть майстер налаштування (Install suggested plugins), створіть адміністратора. Не публікуйте пароль на скріншотах.

## 2. Allure

Manage Jenkins → Tools → Allure Commandline installations → Add Allure Commandline.
Name: Allure. Зніміть Install automatically і вкажіть домашню папку /opt/allure. Save.
Якщо плагін Allure не відображається, перевірте Manage Jenkins → Plugins → Installed plugins.

## 3. Pipeline

New Item → назва CI-CD-Pipeline → Pipeline → OK.
Pipeline → Definition: Pipeline script from SCM.
SCM: Git. Repository URL: https://github.com/wasyandefoltny/ci-cd-pipeline.git
Branch Specifier: */main. Script Path: Jenkinsfile. Save.
Натисніть Build Now. Poll SCM автоматично перевіряє нові коміти приблизно кожні 5 хвилин після першого запуску.

## 4. Докази виконання

- Stage View: Checkout, Lint, Install, Test.
- Console Output: знайдіть Your code has been rated at .../10.
- Allure Report: три сценарії авторизації. Запустіть Pipeline повторно, щоб з'явилася історія.
- Посилання: https://github.com/wasyandefoltny/ci-cd-pipeline

Очікуваний результат (не підтверджений фактичним запуском): 3 passed, 0 failed.

## 5. Повторний запуск контейнера

```powershell
docker start jenkins
```

Для перевірки інструментів:
```powershell
docker exec jenkins python3 --version
docker exec jenkins chromium --version
docker exec jenkins allure --version
```
