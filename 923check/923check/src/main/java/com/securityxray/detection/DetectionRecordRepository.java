package com.securityxray.detection;

import com.securityxray.organization.Organization;
import org.springframework.data.jpa.repository.JpaRepository;

import java.time.Instant;
import java.util.List;

public interface DetectionRecordRepository extends JpaRepository<DetectionRecord, Long> {
    List<DetectionRecord> findByOrganizationAndDetectedAtBetweenOrderByDetectedAtDesc(Organization organization, Instant start, Instant end);
    List<DetectionRecord> findByOrganizationOrderByDetectedAtDesc(Organization organization);
}




