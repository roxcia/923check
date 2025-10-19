package com.securityxray.api;

import com.securityxray.detection.DetectionResultRepository;
import com.securityxray.detection.DetectionRecord;
import com.securityxray.detection.DetectionRecordRepository;
import com.securityxray.organization.Organization;
import com.securityxray.organization.OrganizationRepository;
import com.securityxray.disposal.DisposalRecordRepository;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;
import java.time.Instant;
import java.util.List;

@RestController
@RequestMapping("/api/stats")
@CrossOrigin(origins = "*", allowCredentials = "false")
public class StatsController {
    private final DetectionResultRepository detectionResultRepository;
    private final DisposalRecordRepository disposalRecordRepository;
    private final DetectionRecordRepository detectionRecordRepository;
    private final OrganizationRepository organizationRepository;

    public StatsController(DetectionResultRepository detectionResultRepository, DisposalRecordRepository disposalRecordRepository, DetectionRecordRepository detectionRecordRepository, OrganizationRepository organizationRepository) {
        this.detectionResultRepository = detectionResultRepository;
        this.disposalRecordRepository = disposalRecordRepository;
        this.detectionRecordRepository = detectionRecordRepository;
        this.organizationRepository = organizationRepository;
    }

    @GetMapping
    public ResponseEntity<?> stats() {
        long detections = detectionResultRepository.count();
        long disposals = disposalRecordRepository.count();
        return ResponseEntity.ok(Map.of(
                "detections", detections,
                "disposals", disposals
        ));
    }

    @GetMapping("/records")
    public ResponseEntity<?> recordsByOrgAndTime(@RequestParam("orgCode") String orgCode,
                                                 @RequestParam(value = "start", required = false) String start,
                                                 @RequestParam(value = "end", required = false) String end) {
        Organization org = organizationRepository.findByCode(orgCode).orElse(null);
        if (org == null) {
            return ResponseEntity.badRequest().body(Map.of("message", "机构不存在"));
        }
        List<DetectionRecord> list;
        if (start != null && end != null) {
            Instant s = Instant.parse(start);
            Instant e = Instant.parse(end);
            list = detectionRecordRepository.findByOrganizationAndDetectedAtBetweenOrderByDetectedAtDesc(org, s, e);
        } else {
            list = detectionRecordRepository.findByOrganizationOrderByDetectedAtDesc(org);
        }
        return ResponseEntity.ok(list);
    }

    @DeleteMapping("/records/{id}")
    public ResponseEntity<?> deleteRecord(@PathVariable("id") Long id) {
        try {
            if (detectionRecordRepository.existsById(id)) {
                detectionRecordRepository.deleteById(id);
                return ResponseEntity.ok(Map.of("message", "记录删除成功"));
            } else {
                return ResponseEntity.badRequest().body(Map.of("message", "记录不存在"));
            }
        } catch (Exception e) {
            return ResponseEntity.badRequest().body(Map.of("message", "删除失败: " + e.getMessage()));
        }
    }
}
