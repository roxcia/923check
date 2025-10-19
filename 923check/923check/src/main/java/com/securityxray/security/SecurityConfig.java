package com.securityxray.security;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.http.HttpMethod;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.AuthenticationProvider;
import org.springframework.security.authentication.dao.DaoAuthenticationProvider;
import org.springframework.security.config.annotation.authentication.configuration.AuthenticationConfiguration;
import org.springframework.security.config.annotation.method.configuration.EnableMethodSecurity;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.http.SessionCreationPolicy;
import org.springframework.security.core.userdetails.UserDetailsService;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.security.web.authentication.UsernamePasswordAuthenticationFilter;

@Configuration
@EnableMethodSecurity
public class SecurityConfig {
    private final JwtFilter jwtFilter;
    private final UserDetailsService userDetailsService;
    private final PasswordEncoder passwordEncoder;

    public SecurityConfig(JwtFilter jwtFilter, UserDetailsService userDetailsService, PasswordEncoder passwordEncoder) {
        this.jwtFilter = jwtFilter;
        this.userDetailsService = userDetailsService;
        this.passwordEncoder = passwordEncoder;
    }

    @Bean
    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        http.csrf(csrf -> csrf.disable())
                .cors(cors -> cors.and()) // 启用Spring Security的CORS，使用我们的配置
                .sessionManagement(sm -> sm.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
                .authorizeHttpRequests(auth -> auth
                        .requestMatchers(HttpMethod.OPTIONS, "/**").permitAll() // 允许所有OPTIONS请求
                        .requestMatchers("/api/auth/**").permitAll()
                        .requestMatchers("/api/org/**").permitAll() // 允许所有机构相关接口
                        .requestMatchers("/api/health").permitAll()
                        .requestMatchers("/api/inference/health").permitAll()
                        .requestMatchers("/api/stats/**").permitAll() // 允许统计查询接口
                        .requestMatchers("/api/images/upload").permitAll() // 允许图片上传无需认证（测试用）
                        .requestMatchers(HttpMethod.GET, "/").permitAll()
                        .requestMatchers("/frontend.html").permitAll() // 允许访问前端页面
                        .requestMatchers("/**/*.html").permitAll() // 允许访问所有HTML文件
                        .requestMatchers("/**/*.css").permitAll() // 允许访问CSS文件
                        .requestMatchers("/**/*.js").permitAll() // 允许访问JS文件
                        .requestMatchers("/**/*.png").permitAll() // 允许访问PNG文件
                        .requestMatchers("/**/*.jpg").permitAll() // 允许访问JPG文件
                        .requestMatchers("/**/*.jpeg").permitAll() // 允许访问JPEG文件
                        .requestMatchers("/**/*.gif").permitAll() // 允许访问GIF文件
                        .requestMatchers("/**/*.ico").permitAll() // 允许访问ICO文件
                        .anyRequest().authenticated()
                )
                .addFilterBefore(jwtFilter, UsernamePasswordAuthenticationFilter.class);
        return http.build();
    }

    @Bean
    public AuthenticationProvider authenticationProvider() {
        DaoAuthenticationProvider provider = new DaoAuthenticationProvider();
        provider.setUserDetailsService(userDetailsService);
        provider.setPasswordEncoder(passwordEncoder);
        return provider;
    }

    @Bean
    public AuthenticationManager authenticationManager(AuthenticationConfiguration config) throws Exception {
        return config.getAuthenticationManager();
    }
}


