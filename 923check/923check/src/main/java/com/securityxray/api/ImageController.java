package com.securityxray.api;

import com.securityxray.detection.DetectionResult;
import com.securityxray.detection.DetectionResultRepository;
import com.securityxray.image.ImageAsset;
import com.securityxray.image.ImageService;
import com.securityxray.inference.InferenceClient;
import com.securityxray.detection.DetectionRecord;
import com.securityxray.detection.DetectionRecordRepository;
import com.securityxray.detection.DetectionFinding;
import com.securityxray.detection.DetectionFindingRepository;
import com.securityxray.organization.Organization;
import com.securityxray.organization.OrganizationRepository;
import com.securityxray.user.User;
import com.securityxray.user.UserRepository;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.File;
import java.util.Map;
import java.util.HashMap;
import java.util.List;

@RestController
@RequestMapping("/api/images")
@CrossOrigin(origins = "*", allowCredentials = "false")
public class ImageController {
    private final ImageService imageService;
    private final UserRepository userRepository;
    private final InferenceClient inferenceClient;
    private final DetectionResultRepository detectionResultRepository;
    private final DetectionRecordRepository detectionRecordRepository;
    private final DetectionFindingRepository detectionFindingRepository;
    private final OrganizationRepository organizationRepository;

    public ImageController(ImageService imageService, UserRepository userRepository, InferenceClient inferenceClient, DetectionResultRepository detectionResultRepository, DetectionRecordRepository detectionRecordRepository, DetectionFindingRepository detectionFindingRepository, OrganizationRepository organizationRepository) {
        this.imageService = imageService;
        this.userRepository = userRepository;
        this.inferenceClient = inferenceClient;
        this.detectionResultRepository = detectionResultRepository;
        this.detectionRecordRepository = detectionRecordRepository;
        this.detectionFindingRepository = detectionFindingRepository;
        this.organizationRepository = organizationRepository;
    }

    @PostMapping("/upload")
    public ResponseEntity<?> upload(@RequestParam("file") MultipartFile file, jakarta.servlet.http.HttpServletRequest request) throws Exception {
        String username = SecurityContextHolder.getContext().getAuthentication().getName();
        
        // 处理匿名用户或测试环境
        User user;
        if (username == null || username.equals("anonymousUser") || username.equals("anonymous")) {
            // 为测试环境使用现有用户，优先使用admin，其次使用test_user
            user = userRepository.findByUsername("admin")
                .orElse(userRepository.findByUsername("test_user")
                    .orElseGet(() -> {
                        // 如果都不存在，创建一个默认用户
                        User defaultUser = new User();
                        defaultUser.setUsername("test_user");
                        defaultUser.setDisplayName("测试用户");
                        defaultUser.setPasswordHash("$2a$10$dummy.hash.for.testing");
                        try {
                            return userRepository.save(defaultUser);
                        } catch (Exception e) {
                            // 如果创建失败，返回一个临时用户对象
                            System.err.println("用户创建失败，使用临时用户: " + e.getMessage());
                            return defaultUser;
                        }
                    }));
        } else {
            user = userRepository.findByUsername(username).orElseThrow();
        }
        ImageAsset asset = imageService.storeImage(file, user);

        // 直接使用原始文件进行推理，而不是文件路径
        Map<String, Object> result = inferenceClient.detect(file);
        Boolean hasContraband = (Boolean) result.getOrDefault("has_contraband", false);

        DetectionResult dr = new DetectionResult();
        dr.setImage(asset);
        dr.setHasContraband(hasContraband);
        
        // 创建一个极简的JSON，只保留最基本信息
        Map<String, Object> simplifiedResult = new HashMap<>();
        simplifiedResult.put("has_contraband", result.get("has_contraband"));
        simplifiedResult.put("total_detections", result.get("total_detections"));
        simplifiedResult.put("confidence_threshold", result.get("confidence_threshold"));
        simplifiedResult.put("findings_count", result.get("findings") != null ? ((List<?>) result.get("findings")).size() : 0);
        simplifiedResult.put("timestamp", System.currentTimeMillis());
        
        String rawJson = com.fasterxml.jackson.databind.json.JsonMapper.builder().build().writeValueAsString(simplifiedResult);
        dr.setRawJson(rawJson);
        detectionResultRepository.save(dr);

        // 从过滤器放入的请求属性获取机构编码（值班登录）
        String orgCode = (String) request.getAttribute("orgCode");

        if (orgCode == null || orgCode.isBlank()) {
            return ResponseEntity.status(403).body(Map.of("message", "请先进行值班登录(需要机构编码)"));
        }
        Organization org = organizationRepository.findByCode(orgCode).orElse(null);
        if (org == null) {
            return ResponseEntity.badRequest().body(Map.of("message", "机构不存在"));
        }

        DetectionRecord record = new DetectionRecord();
        record.setOrganization(org);
        record.setOperator(user);
        record.setImage(asset);
        record.setStatus(Boolean.TRUE.equals(hasContraband) ? "FAIL" : "PASS");
        record.setDetectedAt(java.time.Instant.now());
        detectionRecordRepository.save(record);

        if (Boolean.TRUE.equals(hasContraband)) {
            Object findingsObj = result.get("findings");
            if (findingsObj instanceof java.util.List<?> list) {
                java.util.List<DetectionFinding> toSave = new java.util.ArrayList<>();
                for (Object o : list) {
                    if (o instanceof java.util.Map<?,?> m) {
                        DetectionFinding f = new DetectionFinding();
                        f.setRecord(record);
                        Object label = m.get("label");
                        Object score = m.get("score");
                        Object disposal = m.get("disposal");
                        f.setLabel(label == null ? "" : String.valueOf(label));
                        f.setScore(score instanceof Number n ? n.doubleValue() : 0.0);
                        f.setDisposal(disposal == null ? null : String.valueOf(disposal));
                        toSave.add(f);
                    }
                }
                if (!toSave.isEmpty()) {
                    detectionFindingRepository.saveAll(toSave);
                }
            }
        }

        return ResponseEntity.ok(Map.of(
                "imageId", asset.getId(),
                "detectionId", dr.getId(),
                "hasContraband", hasContraband,
                "result", result,
                "recordId", record.getId()
        ));
    }
}
