pipeline {
    agent any

    environment {
        IMAGE   = 'vulnerable-app'
        NETWORK = 'devsecops-net'
    }

    stages {
        stage('Build') {
            steps {
                sh 'docker build -t $IMAGE:$BUILD_NUMBER -t $IMAGE:latest .'
            }
        }

        stage('Test') {
            steps {
                sh 'docker run --rm $IMAGE:latest python -m unittest -v test_app'
            }
        }

        stage('Analyze') {
            steps {
                script { scannerHome = tool 'SonarScanner' }
                withSonarQubeEnv('sonarqube') {
                    sh "SONAR_TOKEN=\"\$SONAR_AUTH_TOKEN\" ${scannerHome}/bin/sonar-scanner"
                }
            }
        }

        stage('Security Test') {
            stages {
                stage('Dependency-Check') {
                    steps {
                        withCredentials([string(credentialsId: 'nvd-api-key', variable: 'NVD_KEY')]) {
                            dependencyCheck additionalArguments: "--scan requirements.txt --hints odc-hints.xml --format HTML --format XML --enableExperimental --nvdApiKey ${NVD_KEY}",
                                            odcInstallation: 'dependency-check'
                        }
                        dependencyCheckPublisher pattern: 'dependency-check-report.xml'
                    }
                }
                stage('OWASP ZAP') {
                    steps {
                        sh '''
                            docker rm -f zap-target zap || true
                            docker run -d --name zap-target --network $NETWORK $IMAGE:latest
                            sleep 10
                            docker run --name zap --network $NETWORK ghcr.io/zaproxy/zaproxy:stable \
                                sh -c "mkdir -p /zap/wrk && zap-full-scan.py -t http://zap-target:5000/ -m 1 -r zap-report.html" || true
                            docker cp zap:/zap/wrk/zap-report.html ./zap-report.html || true
                            docker rm -f zap zap-target || true
                        '''
                    }
                }
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f vulnerable-app || true
                    docker run -d --name vulnerable-app --network $NETWORK -p 5000:5000 $IMAGE:latest
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'zap-report.html, dependency-check-report.html, dependency-check-report.xml', allowEmptyArchive: true
        }
    }
}
