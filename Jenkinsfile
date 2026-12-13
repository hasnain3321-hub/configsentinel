pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Validate') {
            steps {
                sh '''
                    test -s configs/docker/Dockerfile
                    test -s configs/kubernetes/deployment.yaml
                    test -s configs/terraform/main.tf
                    test -s .trivy-image
                    bash -n scripts/security-gate.sh
                    mkdir -p reports
                    echo "Configuration validation passed"
                '''
            }
        }

        stage('Negative Security Test') {
            steps {
                sh '''
                    STATUS=0

                    bash scripts/security-gate.sh \
                      docs/insecure-baseline \
                      > reports/negative-test.txt 2>&1 \
                      || STATUS=$?

                    tail -n 10 reports/negative-test.txt

                    test "$STATUS" -eq 42

                    echo "PASS: Insecure baseline blocked"
                '''
            }
        }

        stage('Configuration Security Gate') {
            steps {
                sh '''
                    bash -o pipefail -c \
                    'bash scripts/security-gate.sh configs \
                    2>&1 | tee reports/security-gate.txt'
                '''
            }
        }

        stage('Release Approval') {
            steps {
                echo 'Configuration security policy passed'
                echo 'Configurations eligible for further validation'
            }
        }
    }

    post {
        always {
            archiveArtifacts(
                artifacts: 'reports/*.txt',
                allowEmptyArchive: true
            )
        }

        success {
            echo 'CONFIGSENTINEL: SECURITY APPROVED'
        }

        failure {
            echo 'CONFIGSENTINEL: RELEASE BLOCKED'
        }
    }
}
