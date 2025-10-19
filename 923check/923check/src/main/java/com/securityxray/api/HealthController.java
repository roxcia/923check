package com.securityxray.api;

import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*", allowCredentials = "false")
public class HealthController {
    
    @GetMapping("/health")
    public java.util.Map<String, Object> health() {
        java.util.Map<String, Object> response = new java.util.HashMap<>();
        response.put("status", "healthy");
        response.put("message", "后端服务正常运行");
        response.put("timestamp", System.currentTimeMillis());
        return response;
    }
}