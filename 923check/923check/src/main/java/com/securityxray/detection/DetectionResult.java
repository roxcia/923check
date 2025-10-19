package com.securityxray.detection;

import com.securityxray.image.ImageAsset;
import jakarta.persistence.*;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

import java.time.Instant;

@Entity
@Table(name = "detection_results")
@Getter
@Setter
@NoArgsConstructor
public class DetectionResult {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(optional = false)
    @JoinColumn(name = "image_id")
    private ImageAsset image;

    @Lob
    private String rawJson;

    @Column
    private Boolean hasContraband;

    @Column(name = "created_at", nullable = false)
    private Instant createdAt = Instant.now();

    public Long getId() {
        return this.id;
    }

    public void setImage(ImageAsset image) {
        this.image = image;
    }

    public void setRawJson(String rawJson) {
        this.rawJson = rawJson;
    }

    public void setHasContraband(Boolean hasContraband) {
        this.hasContraband = hasContraband;
    }
}

