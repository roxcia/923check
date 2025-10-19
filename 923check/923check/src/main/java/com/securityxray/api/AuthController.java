package com.securityxray.api;

import com.securityxray.security.JwtUtil;
import com.securityxray.user.User;
import com.securityxray.user.UserRepository;
import com.securityxray.user.UserService;
import jakarta.validation.constraints.NotBlank;
import org.springframework.http.ResponseEntity;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/auth")
@CrossOrigin(origins = "*", allowCredentials = "false")
public class AuthController {
    private final AuthenticationManager authenticationManager;
    private final JwtUtil jwtUtil;
    private final UserService userService;
    private final UserRepository userRepository;

    public AuthController(AuthenticationManager authenticationManager, JwtUtil jwtUtil, UserService userService, UserRepository userRepository) {
        this.authenticationManager = authenticationManager;
        this.jwtUtil = jwtUtil;
        this.userService = userService;
        this.userRepository = userRepository;
    }

    public record LoginRequest(@NotBlank String username, @NotBlank String password) {}
    public record RegisterRequest(@NotBlank String username, @NotBlank String password) {}
    public record DutyLoginRequest(@NotBlank String username, @NotBlank String password, @NotBlank String orgCode) {}

    @PostMapping("/login")
    public ResponseEntity<?> login(@RequestBody LoginRequest request) {
        Authentication authentication = authenticationManager.authenticate(new UsernamePasswordAuthenticationToken(request.username(), request.password()));
        SecurityContextHolder.getContext().setAuthentication(authentication);
        String token = jwtUtil.generateToken(request.username());
        User user = userRepository.findByUsername(request.username()).orElseThrow();
        return ResponseEntity.ok(Map.of("token", token, "displayName", user.getDisplayName()));
    }

    @PostMapping("/duty-login")
    public ResponseEntity<?> dutyLogin(@RequestBody DutyLoginRequest request) {
        Authentication authentication = authenticationManager.authenticate(new UsernamePasswordAuthenticationToken(request.username(), request.password()));
        SecurityContextHolder.getContext().setAuthentication(authentication);
        String token = jwtUtil.generateTokenWithOrg(request.username(), request.orgCode());
        User user = userRepository.findByUsername(request.username()).orElseThrow();
        return ResponseEntity.ok(Map.of("token", token, "displayName", user.getDisplayName(), "orgCode", request.orgCode()));
    }

    @PostMapping("/register")
    public ResponseEntity<?> register(@RequestBody RegisterRequest request) {
        User user = userService.register(request.username(), request.password());
        String token = jwtUtil.generateToken(user.getUsername());
        return ResponseEntity.ok(Map.of("token", token, "displayName", user.getDisplayName()));
    }


    @GetMapping("/me")
    public ResponseEntity<?> me() {
        String username = SecurityContextHolder.getContext().getAuthentication().getName();
        User user = userRepository.findByUsername(username).orElseThrow();
        return ResponseEntity.ok(Map.of("username", user.getUsername(), "displayName", user.getDisplayName()));
    }

    @PostMapping("/logout")
    public ResponseEntity<?> logout() {
        // 清除安全上下文
        SecurityContextHolder.clearContext();
        return ResponseEntity.ok(Map.of("message", "注销成功"));
    }
}

