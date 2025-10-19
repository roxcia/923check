package com.securityxray.disposal;

import com.securityxray.detection.DetectionResult;
import com.securityxray.user.User;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

import java.time.Instant;

@Entity
@Table(name = "disposal_records")
@Getter
@Setter
@NoArgsConstructor
public class DisposalRecord {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(optional = false)
    @JoinColumn(name = "detection_id")
    private DetectionResult detection;

    @ManyToOne(optional = false)
    @JoinColumn(name = "operator_id")
    private User operator;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false)
    private DisposalType type;

    @Column
    private String note;

    @Column(name = "created_at", nullable = false)
    private Instant createdAt = Instant.now();

    public Long getId() {
        return this.id;
    }

    public void setDetection(DetectionResult detection) {
        this.detection = detection;
    }

    public void setOperator(User operator) {
        this.operator = operator;
    }

    public void setType(DisposalType type) {
        this.type = type;
    }

    public void setNote(String note) {
        this.note = note;
    }
}


