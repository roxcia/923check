package com.securityxray.detection;

import org.springframework.data.jpa.repository.JpaRepository;

public interface DetectionResultRepository extends JpaRepository<DetectionResult, Long> {
}
