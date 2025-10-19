package com.securityxray.detection;

import jakarta.persistence.*;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Entity
@Table(name = "detection_findings", indexes = {
        @Index(name = "idx_finding_record", columnList = "record_id")
})
@Getter
@Setter
@NoArgsConstructor
public class DetectionFinding {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(optional = false)
    @JoinColumn(name = "record_id")
    private DetectionRecord record;

    @Column(nullable = false)
    private String label;

    @Column(nullable = false)
    private Double score;

    @Column
    private String disposal; // DisposalType, nullable
}




