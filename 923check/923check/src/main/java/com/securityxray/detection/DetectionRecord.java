package com.securityxray.detection;

import com.securityxray.image.ImageAsset;
import com.securityxray.organization.Organization;
import com.securityxray.user.User;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

import java.time.Instant;

@Entity
@Table(name = "detection_records", indexes = {
        @Index(name = "idx_detection_org_time", columnList = "organization_id, detected_at"),
        @Index(name = "idx_detection_operator", columnList = "operator_id"),
        @Index(name = "idx_detection_image", columnList = "image_id")
})
@Getter
@Setter
@NoArgsConstructor
public class DetectionRecord {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(optional = false)
    @JoinColumn(name = "organization_id")
    private Organization organization;

    @ManyToOne(optional = false)
    @JoinColumn(name = "operator_id")
    private User operator;

    @ManyToOne(optional = false)
    @JoinColumn(name = "image_id")
    private ImageAsset image;

    @Column(nullable = false, length = 16)
    private String status; // PASS / FAIL

    @Column(name = "detected_at", nullable = false)
    private Instant detectedAt = Instant.now();

    public Long getId() {
        return this.id;
    }
}


