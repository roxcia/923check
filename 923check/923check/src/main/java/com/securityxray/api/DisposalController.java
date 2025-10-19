package com.securityxray.api;

import com.securityxray.detection.DetectionResultRepository;
import com.securityxray.disposal.DisposalRecord;
import com.securityxray.disposal.DisposalRecordRepository;
import com.securityxray.disposal.DisposalType;
import com.securityxray.user.User;
import com.securityxray.user.UserRepository;
import jakarta.validation.constraints.NotNull;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/disposal")
public class DisposalController {
    private final DisposalRecordRepository disposalRecordRepository;
    private final DetectionResultRepository detectionResultRepository;
    private final UserRepository userRepository;

    public DisposalController(DisposalRecordRepository disposalRecordRepository, DetectionResultRepository detectionResultRepository, UserRepository userRepository) {
        this.disposalRecordRepository = disposalRecordRepository;
        this.detectionResultRepository = detectionResultRepository;
        this.userRepository = userRepository;
    }

    public record DisposalRequest(@NotNull Long detectionId, @NotNull DisposalType type, String note) {}

    @PostMapping
    public ResponseEntity<?> create(@RequestBody DisposalRequest request) {
        var detection = detectionResultRepository.findById(request.detectionId()).orElseThrow();
        String username = SecurityContextHolder.getContext().getAuthentication().getName();
        User operator = userRepository.findByUsername(username).orElseThrow();

        DisposalRecord record = new DisposalRecord();
        record.setDetection(detection);
        record.setOperator(operator);
        record.setType(request.type());
        record.setNote(request.note());
        disposalRecordRepository.save(record);

        return ResponseEntity.ok(Map.of("id", record.getId()));
    }
}

