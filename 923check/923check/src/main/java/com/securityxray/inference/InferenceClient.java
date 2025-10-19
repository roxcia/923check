package com.securityxray.inference;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.io.FileSystemResource;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Component;
import org.springframework.util.LinkedMultiValueMap;
import org.springframework.util.MultiValueMap;
import org.springframework.web.client.RestClient;
import org.springframework.web.client.ResourceAccessException;
import org.springframework.web.client.HttpClientErrorException;
import org.springframework.web.client.HttpServerErrorException;

import java.io.File;
import java.time.Duration;
import java.util.Map;
import java.util.HashMap;
import java.util.List;
import java.util.ArrayList;
import org.springframework.web.multipart.MultipartFile;

@Component
public class InferenceClient {
    private final RestClient restClient;
    private final String baseUrl;

    public InferenceClient(@Value("${app.inference.base-url}") String baseUrl,
                           @Value("${app.inference.timeout-seconds}") long timeoutSeconds) {
        this.baseUrl = baseUrl;
        this.restClient = RestClient.builder()
                .baseUrl(baseUrl)
                .build();
    }

    public Map<String, Object> detect(MultipartFile imageFile) {
        try {
            MultiValueMap<String, Object> body = new LinkedMultiValueMap<>();
            body.add("image", imageFile.getResource());
            
            Map<String, Object> result = restClient.post()
                    .uri("/infer")
                    .contentType(MediaType.MULTIPART_FORM_DATA)
                    .body(body)
                    .retrieve()
                    .body(Map.class);
                    
            // 确保返回结果包含必要字段
            if (result == null) {
                return createFallbackResult("推理服务返回空结果");
            }
            
            // 验证结果格式
            if (!result.containsKey("has_contraband")) {
                result.put("has_contraband", false);
            }
            if (!result.containsKey("findings")) {
                result.put("findings", new ArrayList<>());
            }
            
            // 确保设置fallback字段为false，表示推理服务正常工作
            result.put("fallback", false);
            
            return result;
            
        } catch (ResourceAccessException e) {
            // 推理服务不可用
            System.err.println("推理服务不可用 (" + baseUrl + "): " + e.getMessage());
            return createFallbackResult("推理服务不可用，请检查推理服务是否启动");
            
        } catch (HttpClientErrorException e) {
            // 客户端错误（4xx）
            System.err.println("推理服务客户端错误: " + e.getStatusCode() + " - " + e.getMessage());
            return createFallbackResult("推理服务客户端错误: " + e.getStatusCode());
            
        } catch (HttpServerErrorException e) {
            // 服务器错误（5xx）
            System.err.println("推理服务服务器错误: " + e.getStatusCode() + " - " + e.getMessage());
            return createFallbackResult("推理服务服务器错误: " + e.getStatusCode());
            
        } catch (Exception e) {
            // 其他异常
            System.err.println("推理服务调用异常: " + e.getMessage());
            e.printStackTrace();
            return createFallbackResult("推理服务调用异常: " + e.getMessage());
        }
    }
    
    // 重载方法以支持File参数
    public Map<String, Object> detect(File imageFile) {
        try {
            MultiValueMap<String, Object> body = new LinkedMultiValueMap<>();
            body.add("image", new FileSystemResource(imageFile));
            
            Map<String, Object> result = restClient.post()
                    .uri("/infer")
                    .contentType(MediaType.MULTIPART_FORM_DATA)
                    .body(body)
                    .retrieve()
                    .body(Map.class);
                    
            // 确保返回结果包含必要字段
            if (result == null) {
                return createFallbackResult("推理服务返回空结果");
            }
            
            // 验证结果格式
            if (!result.containsKey("has_contraband")) {
                result.put("has_contraband", false);
            }
            if (!result.containsKey("findings")) {
                result.put("findings", new ArrayList<>());
            }
            
            // 确保设置fallback字段为false，表示推理服务正常工作
            result.put("fallback", false);
            
            return result;
            
        } catch (ResourceAccessException e) {
            // 推理服务不可用
            System.err.println("推理服务不可用 (" + baseUrl + "): " + e.getMessage());
            return createFallbackResult("推理服务不可用，请检查推理服务是否启动");
            
        } catch (HttpClientErrorException e) {
            // 客户端错误（4xx）
            System.err.println("推理服务客户端错误: " + e.getStatusCode() + " - " + e.getMessage());
            return createFallbackResult("推理服务客户端错误: " + e.getStatusCode());
            
        } catch (HttpServerErrorException e) {
            // 服务器错误（5xx）
            System.err.println("推理服务服务器错误: " + e.getStatusCode() + " - " + e.getMessage());
            return createFallbackResult("推理服务服务器错误: " + e.getStatusCode());
            
        } catch (Exception e) {
            // 其他异常
            System.err.println("推理服务调用异常: " + e.getMessage());
            e.printStackTrace();
            return createFallbackResult("推理服务调用异常: " + e.getMessage());
        }
    }
    
    /**
     * 创建降级处理结果
     */
    private Map<String, Object> createFallbackResult(String message) {
        Map<String, Object> fallbackResult = new HashMap<>();
        fallbackResult.put("has_contraband", false);
        fallbackResult.put("findings", new ArrayList<>());
        fallbackResult.put("fallback", true);
        fallbackResult.put("message", message);
        fallbackResult.put("confidence_threshold", 0.5);
        fallbackResult.put("total_detections", 0);
        return fallbackResult;
    }
    
    /**
     * 检查推理服务健康状态
     */
    public boolean isHealthy() {
        try {
            Map<String, Object> health = restClient.get()
                    .uri("/health")
                    .retrieve()
                    .body(Map.class);
            return health != null && Boolean.TRUE.equals(health.get("model_loaded"));
        } catch (Exception e) {
            System.err.println("推理服务健康检查失败: " + e.getMessage());
            return false;
        }
    }
}

