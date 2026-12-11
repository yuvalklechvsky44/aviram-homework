pipelineJob('build-flask-inventory') {
    definition {
        cpsScm {
            scm {
                git {
                    remote {
                        url('https://github.com/yuvalklechvsky44/aviram-homework.git')
                    }
                    branches('*/main')
                }
            }
            scriptPath('Assignment 1/Jenkinsfile')
        }
    }
}

pipelineJob('build-nginx-proxy') {
    properties {
        pipelineTriggers {
            triggers {
                upstream {
                    upstreamProjects('build-flask-inventory')
                }
            }
        }
    }
    definition {
        cpsScm {
            scm {
                git {
                    remote {
                        url('https://github.com/yuvalklechvsky44/aviram-homework.git')
                    }
                    branches('*/main')
                }
            }
            scriptPath('Assignment 2/Jenkinsfile')
        }
    }
}

pipelineJob('verify-flask-nginx') {
    properties {
        pipelineTriggers {
            triggers {
                upstream {
                    upstreamProjects('build-nginx-proxy')
                }
            }
        }
    }
    definition {
        cpsScm {
            scm {
                git {
                    remote {
                        url('https://github.com/yuvalklechvsky44/aviram-homework.git')
                    }
                    branches('*/main')
                }
            }
            scriptPath('Assignment 3/Jenkinsfile')
        }
    }
}