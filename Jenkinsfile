pipeline {
    agent any
    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '15'))
    }
    triggers {
        pollSCM('H/5 * * * *')
    }
    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                checkout scm
            }
        }
        stage('Lint') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install pylint==3.3.3
                    .venv/bin/python -m pylint --disable=C,R,import-error --fail-under=8 features/steps/ pages/ features/environment.py
                '''
            }
        }
        stage('Install') {
            steps {
                sh '.venv/bin/python -m pip install -r requirements.txt'
            }
        }
        stage('Test') {
            steps {
                catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                    sh '.venv/bin/behave -f allure_behave.formatter:AllureFormatter -o allure-results -f pretty'
                }
            }
        }
    }
    post {
        always {
            script {
                if (fileExists('allure-results')) {
                    allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
                    archiveArtifacts artifacts: 'allure-results/**', allowEmptyArchive: true
                } else {
                    echo 'No test results available: tests did not run.'
                }
            }
        }
        failure {
            echo 'Pipeline failed.'
        }
    }
}
