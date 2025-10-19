package com.securityxray.api;

import com.securityxray.organization.Organization;
import com.securityxray.organization.OrganizationRepository;
import jakarta.validation.constraints.NotBlank;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/org")
@CrossOrigin(origins = "*", allowCredentials = "false")
public class OrganizationController {
    private final OrganizationRepository organizationRepository;

    public OrganizationController(OrganizationRepository organizationRepository) {
        this.organizationRepository = organizationRepository;
    }

    public record RegisterOrgRequest(@NotBlank String code, @NotBlank String name) {}

    @PostMapping("/register")
    public ResponseEntity<?> register(@RequestBody RegisterOrgRequest request) {
        if (organizationRepository.existsByCode(request.code())) {
            return ResponseEntity.badRequest().body(Map.of("message", "机构编码已存在"));
        }
        Organization org = new Organization();
        org.setCode(request.code());
        org.setName(request.name());
        organizationRepository.save(org);
        return ResponseEntity.ok(Map.of("id", org.getId(), "code", org.getCode(), "name", org.getName()));
    }

    @GetMapping("/check")
    public ResponseEntity<?> checkOrg(@RequestParam("code") String code) {
        boolean exists = organizationRepository.existsByCode(code);
        return ResponseEntity.ok(Map.of("exists", exists));
    }
}




