package com.securityxray.api;

import com.securityxray.inference.InferenceClient;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;
import java.util.HashMap;

@RestController
@RequestMapping("/api/inference")
public class InferenceHealthController {
    private final InferenceClient inferenceClient;

    public InferenceHealthController(InferenceClient inferenceClient) {
        this.inferenceClient = inferenceClient;
    }

    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> getInferenceHealth() {
        Map<String, Object> response = new HashMap<>();
        
        try {
            boolean isHealthy = inferenceClient.isHealthy();
            response.put("healthy", isHealthy);
            response.put("status", isHealthy ? "推理服务正常" : "推理服务不可用");
            response.put("timestamp", System.currentTimeMillis());
            
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            response.put("healthy", false);
            response.put("status", "推理服务检查失败: " + e.getMessage());
            response.put("timestamp", System.currentTimeMillis());
            return ResponseEntity.status(500).body(response);
        }
    }
}
